
from sentence_transformers import SentenceTransformer
from pymilvus import MilvusClient

from query_decomposition import decompose_query
from rag_fusion import reciprocal_rank_fusion


MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

DATABASE_PATH = "data/laptops_milvus.db"
COLLECTION_NAME = "laptop_products"

TOP_K = 5
RRF_K = 60


def search_milvus(client, model, query):
    """Retrieve laptops matching one subquery."""

    query_embedding = model.encode(
        query,
        normalize_embeddings=True
    )

    results = client.search(
        collection_name=COLLECTION_NAME,
        data=[query_embedding.tolist()],
        limit=TOP_K,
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


def display_fused_results(ranked_documents, documents):
    """Display laptops in their fused ranking order."""

    print("\nCONSOLIDATED LAPTOP RANKING")
    print("=" * 70)

    for rank, (document_id, rrf_score) in enumerate(
        ranked_documents,
        start=1
    ):

        result = documents[document_id]
        entity = result["entity"]

        print(f"\nFinal Rank: {rank}")
        print(f"Brand: {entity['brand']}")
        print(f"Product details: {entity['page_content']}")
        print(f"Price: Rs. {entity['price']}")
        print(f"RAM: {entity['ram_gb']} GB")
        print(f"CPU: {entity['cpu_brand']}")
        print(f"GPU Type: {entity['gpu_type']}")
        print(f"RRF Score: {rrf_score:.6f}")
        print("-" * 70)


def main():

    print("QUERY DECOMPOSITION + RAG-FUSION")
    print("=" * 70)

    print("\nLoading embedding model...")
    model = SentenceTransformer(MODEL_NAME)

    print("\nConnecting to Milvus...")
    client = MilvusClient(uri=DATABASE_PATH)

    client.load_collection(
        collection_name=COLLECTION_NAME
    )

    original_query = input(
        "\nEnter your laptop requirement: "
    )

    print("\nGenerating subqueries using Ollama...")

    subqueries = decompose_query(original_query)

    print("\nGenerated Subqueries")
    print("=" * 70)

    for index, query in enumerate(subqueries, start=1):
        print(f"\nSubquery {index}: {query}")

    result_lists = []
    documents = {}

    print("\nPerforming independent Milvus searches...")

    for index, query in enumerate(subqueries, start=1):

        print(f"\nSearching with Subquery {index}...")

        results = search_milvus(
            client,
            model,
            query
        )

        # Store the ranking of document IDs.
        result_lists.append(
            [result["id"] for result in results]
        )

        # Preserve the full result for final display.
        for result in results:
            documents[result["id"]] = result

    print("\nApplying Reciprocal Rank Fusion...")

    ranked_documents = reciprocal_rank_fusion(
        result_lists,
        k=RRF_K
    )

    display_fused_results(
        ranked_documents,
        documents
    )

    unique_count = len(documents)

    print("\n" + "=" * 70)
    print("RAG-FUSION SUMMARY")
    print("=" * 70)
    print(f"Total subqueries: {len(subqueries)}")
    print(f"Total retrieval positions: {sum(len(r) for r in result_lists)}")
    print(f"Unique laptops retrieved: {unique_count}")
    print(f"Final consolidated ranking: {len(ranked_documents)}")

    client.close()


if __name__ == "__main__":
    main()
