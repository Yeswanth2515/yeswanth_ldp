
from sentence_transformers import SentenceTransformer
from pymilvus import MilvusClient

from query_decomposition import decompose_query


MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

DATABASE_PATH = "data/laptops_milvus.db"
COLLECTION_NAME = "laptop_products"

TOP_K = 5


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


def display_results(results, query, query_number):
    """Display the results for one decomposed query."""

    print(f"\nSUBQUERY {query_number}")
    print("=" * 65)
    print(f"Search Query: {query}")

    print("\nRetrieved Laptops:")

    for rank, result in enumerate(results, start=1):

        entity = result["entity"]

        print(f"\nRank: {rank}")
        print(f"Brand: {entity['brand']}")
        print(f"Product details: {entity['page_content']}")
        print(f"Price: Rs. {entity['price']}")
        print(f"RAM: {entity['ram_gb']} GB")
        print(f"CPU: {entity['cpu_brand']}")
        print(f"GPU Type: {entity['gpu_type']}")
        print(f"Similarity Score: {result['distance']:.4f}")
        print("-" * 65)


def main():

    print("QUERY DECOMPOSITION WITH MILVUS")
    print("=" * 65)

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
    print("=" * 65)

    for index, query in enumerate(subqueries, start=1):
        print(f"\nSubquery {index}: {query}")

    print("\nPerforming independent Milvus searches...")

    all_results = []

    for index, query in enumerate(subqueries, start=1):

        print(f"\nSearching with Subquery {index}...")

        results = search_milvus(
            client,
            model,
            query
        )

        all_results.append(results)

    for index, (query, results) in enumerate(
        zip(subqueries, all_results),
        start=1
    ):
        display_results(
            results,
            query,
            index
        )

    total_results = sum(
        len(results) for results in all_results
    )

    print("\n" + "=" * 65)
    print("QUERY DECOMPOSITION SUMMARY")
    print("=" * 65)
    print(f"Total subqueries: {len(subqueries)}")
    print(f"Total retrieval positions: {total_results}")

    unique_ids = {
        result["id"]
        for results in all_results
        for result in results
    }

    print(f"Unique laptops retrieved: {len(unique_ids)}")

    client.close()


if __name__ == "__main__":
    main()
