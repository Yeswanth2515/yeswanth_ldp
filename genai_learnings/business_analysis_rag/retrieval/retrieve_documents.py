
from pathlib import Path

from sentence_transformers import SentenceTransformer
from pymilvus import MilvusClient
from rank_bm25 import BM25Okapi
import re

# --------------------------------------------------
# 1. CONFIGURATION
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]

MILVUS_DB_PATH = (
    Path.home()
    / "AppData"
    / "Local"
    / "RIL_Milvus"
    / "reliance_business.db"
)

COLLECTION_NAME = "ril_documents"

EMBEDDING_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

TOP_K = 10


# --------------------------------------------------
# 2. LOAD EMBEDDING MODEL
# --------------------------------------------------

def load_embedding_model():

    print("Loading embedding model...")

    model = SentenceTransformer(EMBEDDING_MODEL_NAME)

    return model


# --------------------------------------------------
# 3. CONNECT TO MILVUS
# --------------------------------------------------

def connect_to_milvus():

    print("Connecting to Milvus...")

    client = MilvusClient(str(MILVUS_DB_PATH))

    if not client.has_collection(COLLECTION_NAME):
        raise RuntimeError(
            f"Collection '{COLLECTION_NAME}' was not found."
            " Run the ingestion pipeline first."
        )

    client.load_collection(COLLECTION_NAME)

    return client

def load_all_documents(client):

    print("Loading all document chunks from Milvus...")

    documents = client.query(
        collection_name=COLLECTION_NAME,
        filter="id >= 0",
        output_fields=[
            "id",
            "text",
            "source",
            "document_type",
            "category",
            "page",
            "extraction_method",
        ],
        limit=2000,
    )

    print(f"Loaded {len(documents)} document chunks.")

    return documents
def tokenize(text):

    return re.findall(r"\b[a-zA-Z0-9]+\b", text.lower())
def build_bm25_index(documents):

    print("Building BM25 index...")

    tokenized_documents = [
        tokenize(document.get("text", ""))
        for document in documents
    ]

    bm25 = BM25Okapi(tokenized_documents)

    print("BM25 index created successfully.")

    return bm25
def retrieve_bm25_documents(query, documents, bm25):

    print("\nPerforming BM25 keyword search...")

    query_tokens = tokenize(query)

    scores = bm25.get_scores(query_tokens)

    # Get document indexes in descending score order
    ranked_indexes = sorted(
        range(len(scores)),
        key=lambda index: scores[index],
        reverse=True,
    )

    results = []

    for index in ranked_indexes[:TOP_K]:

        results.append({
            "score": scores[index],
            "entity": documents[index],
        })

    return results
# --------------------------------------------------
# 4. RETRIEVE RELEVANT DOCUMENT CHUNKS
# --------------------------------------------------

def retrieve_documents(query, model, client):

    # Convert analyst's question into an embedding
    query_embedding = model.encode(
        query,
        normalize_embeddings=True,
    )

    # Search Milvus for the most similar chunks
    results = client.search(
        collection_name=COLLECTION_NAME,
        data=[query_embedding.tolist()],
        limit=TOP_K,
        output_fields=[
            "text",
            "source",
            "document_type",
            "category",
            "page",
            "extraction_method",
        ],
        search_params={
            "metric_type": "COSINE",
            "params": {},
        },
    )

    return results[0]
def combine_results_with_rrf(dense_results, bm25_results):

    print("\nCombining dense and BM25 results using RRF...")

    RRF_K = 60

    combined_scores = {}
    document_lookup = {}

    # Process dense retrieval rankings
    for rank, result in enumerate(dense_results, start=1):

        document_id = result["id"]

        score = 1 / (RRF_K + rank)

        combined_scores[document_id] = (
            combined_scores.get(document_id, 0) + score
        )

        document_lookup[document_id] = result["entity"]

    # Process BM25 rankings
    for rank, result in enumerate(bm25_results, start=1):

        document_id = result["entity"]["id"]

        score = 1 / (RRF_K + rank)

        combined_scores[document_id] = (
            combined_scores.get(document_id, 0) + score
        )

        document_lookup[document_id] = result["entity"]

    # Sort chunks by their combined RRF scores
    ranked_ids = sorted(
        combined_scores,
        key=lambda document_id: combined_scores[document_id],
        reverse=True,
    )

    fused_results = []

    for document_id in ranked_ids[:TOP_K]:

        fused_results.append({
            "id": document_id,
            "rrf_score": combined_scores[document_id],
            "entity": document_lookup[document_id],
        })

    return fused_results

# --------------------------------------------------
# 5. DISPLAY RETRIEVED RESULTS
# --------------------------------------------------

def display_results(results):

    print("\n========== RETRIEVAL RESULTS ==========")

    if not results:
        print("No relevant documents found.")
        return

    for rank, result in enumerate(results, start=1):

        entity = result["entity"]

        page_number = entity.get("page", -1)

        print(f"\nResult {rank}")
        print("-" * 50)

        print(f"Similarity score: {result['distance']:.4f}")
        print(f"Source: {entity.get('source', 'Unknown')}")
        print(f"Document type: {entity.get('document_type', 'Unknown')}")

        if page_number >= 0:
            print(f"Page: {page_number + 1}")
        else:
            print("Page: Not applicable")

        print(
            "Extraction method:",
            entity.get("extraction_method", "Unknown"),
        )

        print("\nRetrieved text:")
        print(entity.get("text", ""))


# --------------------------------------------------
# 6. MAIN
# --------------------------------------------------


def main():

    query = input("\nEnter your business question: ").strip()

    if not query:
        print("Please enter a question.")
        return

    model = load_embedding_model()
    client = connect_to_milvus()

    try:
        # Load all document chunks
        documents = load_all_documents(client)

        # Build BM25 index
        bm25 = build_bm25_index(documents)

        # Perform dense retrieval
        print("\nRunning dense retrieval...")
        dense_results = retrieve_documents(
            query,
            model,
            client,
        )

        # Perform BM25 retrieval
        print("\nRunning BM25 retrieval...")
        bm25_results = retrieve_bm25_documents(
            query,
            documents,
            bm25,
        )

        # Combine both rankings using RRF
        final_results = combine_results_with_rrf(
            dense_results,
            bm25_results,
        )

        print("\n========== HYBRID RETRIEVAL RESULTS ==========")

        for rank, result in enumerate(final_results, start=1):

            entity = result["entity"]

            print(f"\nResult {rank}")
            print("-" * 50)

            print(f"RRF score: {result['rrf_score']:.6f}")
            print(f"Milvus ID: {result['id']}")
            print(f"Source: {entity.get('source', 'Unknown')}")
            print(f"Document type: {entity.get('document_type', 'Unknown')}")

            page = entity.get("page", -1)

            if page >= 0:
                print(f"Page: {page + 1}")
            else:
                print("Page: Not applicable")

            print("\nRetrieved text:")
            print(entity.get("text", ""))

    finally:
        client.close()


if __name__ == "__main__":
    main()
