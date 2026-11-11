
from sentence_transformers import SentenceTransformer
from pymilvus import MilvusClient

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

DATABASE_PATH = "data/laptops_milvus.db"
COLLECTION_NAME = "laptop_products"

TOP_K = 5


def main():
    # Load the embedding model
    print("Loading embedding model...")
    model = SentenceTransformer(MODEL_NAME)

    # Connect to the laptop Milvus database
    print("Connecting to Milvus...")
    client = MilvusClient(uri=DATABASE_PATH)

    # Load the collection before searching
    print("Loading Milvus collection...")
    client.load_collection(
        collection_name=COLLECTION_NAME
    )

    # Get the user's query
    query = input("\nEnter your laptop requirement: ")

    # Convert the query into an embedding
    query_embedding = model.encode(
        query,
        normalize_embeddings=True
    )

    # Search for similar laptop documents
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

    # Display the retrieved laptops
    print("\nTop matching laptops:\n")

    for index, result in enumerate(results[0], start=1):
        entity = result["entity"]

        print(f"Result {index}")
        print(f"Brand: {entity['brand']}")
        print(f"Product details: {entity['page_content']}")
        print(f"Price: Rs. {entity['price']}")
        print(f"RAM: {entity['ram_gb']} GB")
        print(f"CPU: {entity['cpu_brand']}")
        print(f"GPU Type: {entity['gpu_type']}")
        print(f"Similarity Score: {result['distance']:.4f}")
        print("-" * 60)

    client.close()


if __name__ == "__main__":
    main()
