
from sentence_transformers import SentenceTransformer
from pymilvus import MilvusClient

from step_back import generate_step_back_query


MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

DATABASE_PATH = "data/laptops_milvus.db"
COLLECTION_NAME = "laptop_products"

TOP_K = 5


def search_milvus(client, model, query):
    """Search Milvus using a given query."""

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


def display_results(results, title):
    """Display the retrieved laptop records."""

    print(f"\n{title}")
    print("=" * 65)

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

    print("STEP-BACK RETRIEVAL WITH MILVUS")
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

    print("\nGenerating step-back query using Ollama...")

    step_back_query = generate_step_back_query(
        original_query
    )

    print("\nOriginal Query:")
    print(original_query)

    print("\nGenerated Step-Back Query:")
    print(step_back_query)

    print("\nSearching with original query...")

    original_results = search_milvus(
        client,
        model,
        original_query
    )

    print("\nSearching with step-back query...")

    step_back_results = search_milvus(
        client,
        model,
        step_back_query
    )

    display_results(
        original_results,
        "RESULTS FROM ORIGINAL QUERY"
    )

    display_results(
        step_back_results,
        "RESULTS FROM STEP-BACK QUERY"
    )

    client.close()


if __name__ == "__main__":
    main()
