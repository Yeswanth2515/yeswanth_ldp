
from sentence_transformers import SentenceTransformer
from pymilvus import MilvusClient

from query_rewriting import rewrite_query


# Configuration
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

DATABASE_PATH = "data/laptops_milvus.db"
COLLECTION_NAME = "laptop_products"

TOP_K = 5


def search_laptops(client, model, query):
    """Generate an embedding and retrieve matching laptops."""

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
            "gpu_brand",
            "device_category"
        ]
    )

    return results[0]


def display_results(title, results):
    """Display retrieved laptop details."""

    print("\n" + "=" * 65)
    print(title)
    print("=" * 65)

    if not results:
        print("No matching laptops found.")
        return

    for index, result in enumerate(results, start=1):
        entity = result["entity"]

        print(f"\nResult {index}")
        print(f"Brand: {entity['brand']}")
        print(f"Details: {entity['page_content']}")
        print(f"Price: Rs. {entity['price']}")
        print(f"RAM: {entity['ram_gb']} GB")
        print(f"CPU: {entity['cpu_brand']}")
        print(f"GPU: {entity['gpu_brand']}")
        print(f"Category: {entity['device_category']}")
        print(f"Similarity: {result['distance']:.4f}")
        print("-" * 65)


def main():
    print("QUERY REWRITING + MILVUS SEARCH")
    print("=" * 65)

    original_query = input("\nEnter your laptop requirement: ")

    # Step 1: Rewrite the original query
    print("\n1. Rewriting the query using Ollama...")

    rewritten_query = rewrite_query(original_query)

    print("\nOriginal Query:")
    print(original_query)

    print("\nRewritten Query:")
    print(rewritten_query)

    # Step 2: Load the embedding model
    print("\n2. Loading embedding model...")

    model = SentenceTransformer(EMBEDDING_MODEL)

    # Step 3: Connect to Milvus
    print("\n3. Connecting to Milvus...")

    client = MilvusClient(uri=DATABASE_PATH)

    try:
        client.load_collection(
            collection_name=COLLECTION_NAME
        )

        # Step 4: Search using original query
        print("\n4. Searching with original query...")

        original_results = search_laptops(
            client,
            model,
            original_query
        )

        # Step 5: Search using rewritten query
        print("\n5. Searching with rewritten query...")

        rewritten_results = search_laptops(
            client,
            model,
            rewritten_query
        )

        # Step 6: Display and compare results
        display_results(
            "ORIGINAL QUERY RESULTS",
            original_results
        )

        display_results(
            "REWRITTEN QUERY RESULTS",
            rewritten_results
        )

    finally:
        client.close()


if __name__ == "__main__":
    main()
