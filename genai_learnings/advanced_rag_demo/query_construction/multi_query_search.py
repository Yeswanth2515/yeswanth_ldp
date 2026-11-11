
from sentence_transformers import SentenceTransformer
from pymilvus import MilvusClient

from multi_query import generate_queries


# Configuration
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

DATABASE_PATH = "data/laptops_milvus.db"
COLLECTION_NAME = "laptop_products"

TOP_K = 5


def search_laptops(client, model, query):
    """Search Milvus using one query."""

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


def display_results(query_number, query, results):
    """Display results for one alternative query."""

    print("\n" + "=" * 70)
    print(f"RESULTS FOR QUERY {query_number}")
    print("=" * 70)

    print(f"Search Query: {query}")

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
        print("-" * 70)


def main():
    print("MULTI-QUERY RETRIEVAL + MILVUS")
    print("=" * 70)

    original_query = input("\nEnter your laptop requirement: ")

    # Step 1: Generate alternative queries
    print("\n1. Generating alternative queries...")

    queries = generate_queries(original_query)

    print("\nGenerated Queries:")

    for index, query in enumerate(queries, start=1):
        print(f"{index}. {query}")

    # Step 2: Load embedding model
    print("\n2. Loading embedding model...")

    model = SentenceTransformer(EMBEDDING_MODEL)

    # Step 3: Connect to Milvus
    print("\n3. Connecting to Milvus...")

    client = MilvusClient(uri=DATABASE_PATH)

    try:
        client.load_collection(
            collection_name=COLLECTION_NAME
        )

        # Step 4: Search independently for each query
        print("\n4. Performing searches for all queries...")

        for index, query in enumerate(queries, start=1):
            print(f"\nSearching with Query {index}...")

            results = search_laptops(
                client,
                model,
                query
            )

            display_results(
                index,
                query,
                results
            )

    finally:
        client.close()


if __name__ == "__main__":
    main()
