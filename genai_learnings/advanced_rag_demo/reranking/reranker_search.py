
from sentence_transformers import SentenceTransformer
from pymilvus import MilvusClient

from reranker import load_reranker, rerank_documents


EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

DATABASE_PATH = "data/laptops_milvus.db"
COLLECTION_NAME = "laptop_products"

TOP_K_RETRIEVAL = 20
TOP_K_FINAL = 5


def retrieve_documents(client, embedding_model, query):
    """Retrieve the initial candidate documents from Milvus."""

    query_embedding = embedding_model.encode(
        query,
        normalize_embeddings=True
    )

    results = client.search(
        collection_name=COLLECTION_NAME,
        data=[query_embedding.tolist()],
        limit=TOP_K_RETRIEVAL,
        output_fields=[
            "page_content",
            "brand",
            "price",
            "ram_gb",
            "cpu_brand",
            "gpu_type"
        ]
    )

    return results[0]


def display_results(title, results, score_type):
    """Display laptop results with their relevance scores."""

    print(f"\n{title}")
    print("=" * 75)

    for index, result in enumerate(results, start=1):
        entity = result["entity"]

        print(f"\nRank: {index}")
        print(f"Product: {entity['page_content']}")
        print(f"Brand: {entity['brand']}")
        print(f"Price: Rs. {entity['price']}")
        print(f"RAM: {entity['ram_gb']} GB")
        print(f"CPU: {entity['cpu_brand']}")
        print(f"GPU Type: {entity['gpu_type']}")
        print(f"{score_type}: {result['score']:.4f}")
        print("-" * 75)


def main():
    print("Loading embedding model...")
    embedding_model = SentenceTransformer(EMBEDDING_MODEL)

    print("\nConnecting to Milvus...")
    client = MilvusClient(uri=DATABASE_PATH)

    client.load_collection(
        collection_name=COLLECTION_NAME
    )

    query = input("\nEnter your laptop requirement: ")

    # Step 1: Retrieve candidate documents.
    retrieved_results = retrieve_documents(
        client,
        embedding_model,
        query
    )

    print(f"\nMilvus retrieved {len(retrieved_results)} candidates.")

    # Step 2: Display the initial top 5 results.
    initial_results = []

    for result in retrieved_results[:TOP_K_FINAL]:
        initial_results.append({
            "entity": result["entity"],
            "score": result["distance"]
        })

    display_results(
        "INITIAL RETRIEVAL - TOP 5",
        initial_results,
        "Milvus similarity"
    )

    # Step 3: Load the cross-encoder reranker.
    reranker = load_reranker()

    # Step 4: Prepare documents for reranking.
    documents = [
        result["entity"]["page_content"]
        for result in retrieved_results
    ]

    # Step 5: Rerank all retrieved candidates.
    reranked_documents = rerank_documents(
        reranker,
        query,
        documents
    )

    # Step 6: Match reranked documents with their original metadata.
    result_by_document = {
        result["entity"]["page_content"]: result
        for result in retrieved_results
    }

    final_results = []

    for document, reranker_score in reranked_documents[:TOP_K_FINAL]:
        original_result = result_by_document[document]

        final_results.append({
            "entity": original_result["entity"],
            "score": float(reranker_score)
        })

    # Step 7: Display the final reranked results.
    display_results(
        "CROSS-ENCODER RERANKING - TOP 5",
        final_results,
        "Cross-encoder score"
    )

    client.close()


if __name__ == "__main__":
    main()
