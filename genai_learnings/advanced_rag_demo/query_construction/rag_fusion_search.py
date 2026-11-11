
from sentence_transformers import SentenceTransformer
from pymilvus import MilvusClient

from multi_query import generate_queries
from rag_fusion import reciprocal_rank_fusion


MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

DATABASE_PATH = "data/laptops_milvus.db"
COLLECTION_NAME = "laptop_products"

TOP_K = 5
RRF_K = 60


def search_milvus(client, model, query):
    """Retrieve the top matching laptops for one query."""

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


def main():

    print("RAG-FUSION WITH MILVUS")
    print("=" * 65)

    print("\nLoading embedding model...")
    model = SentenceTransformer(MODEL_NAME)

    print("\nConnecting to Milvus...")
    client = MilvusClient(uri=DATABASE_PATH)

    client.load_collection(
        collection_name=COLLECTION_NAME
    )

    user_query = input(
        "\nEnter your laptop requirement: "
    )

    print("\nGenerating alternative queries using Ollama...")

    queries = generate_queries(user_query)

    print("\nGenerated Queries")
    print("=" * 65)

    for index, query in enumerate(queries, start=1):
        print(f"\nQuery {index}: {query}")

    # Store the ranked results from each query.
    result_lists = []

    # Preserve the original Milvus result for each document ID.
    documents = {}

    print("\nPerforming independent Milvus searches...")

    for index, query in enumerate(queries, start=1):

        print(f"\nSearching with Query {index}...")

        results = search_milvus(
            client,
            model,
            query
        )

        result_lists.append(
            [result["id"] for result in results]
        )

        for result in results:
            documents[result["id"]] = result

        print(f"Retrieved {len(results)} laptops.")

    print("\nCombining rankings using RRF...")

    fused_results = reciprocal_rank_fusion(
        result_lists,
        k=RRF_K
    )

    print("\nFINAL RAG-FUSION RESULTS")
    print("=" * 65)

    for rank, (document_id, rrf_score) in enumerate(
        fused_results,
        start=1
    ):

        result = documents[document_id]
        entity = result["entity"]

        print(f"\nRank: {rank}")
        print(f"Brand: {entity['brand']}")
        print(f"Product details: {entity['page_content']}")
        print(f"Price: Rs. {entity['price']}")
        print(f"RAM: {entity['ram_gb']} GB")
        print(f"CPU: {entity['cpu_brand']}")
        print(f"GPU Type: {entity['gpu_type']}")
        print(f"RRF Score: {rrf_score:.6f}")
        print("-" * 65)

    client.close()


if __name__ == "__main__":
    main()
