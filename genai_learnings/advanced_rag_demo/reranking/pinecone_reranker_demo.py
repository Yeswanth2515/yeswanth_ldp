
import os
from pinecone import Pinecone


MODEL_NAME = "bge-reranker-v2-m3"
TOP_K = 3


def load_pinecone():
    api_key = os.getenv("PINECONE_API_KEY")

    if not api_key:
        raise ValueError("PINECONE_API_KEY environment variable is missing.")

    return Pinecone(api_key=api_key)


def rerank_documents(client, query, documents, top_n=TOP_K):
    response = client.inference.rerank(
        model=MODEL_NAME,
        query=query,
        documents=documents,
        top_n=top_n,
        return_documents=True
    )

    return response.data


def main():
    print("PINECONE RERANKING DEMO")
    print("=" * 60)

    query = (
        "Laptop for Python development with at least 16GB RAM "
        "and good performance for programming."
    )

    documents = [
        "Lenovo laptop with AMD Ryzen 5 processor, 16GB RAM and 512GB SSD. Suitable for programming.",
        "Gaming laptop with NVIDIA graphics, 8GB RAM and Intel Core i5 processor.",
        "Business laptop with Intel Core i7 processor, 16GB RAM and 1TB SSD. Suitable for software development.",
        "Basic laptop with Intel Celeron processor, 4GB RAM and 256GB SSD. Suitable for basic office tasks.",
        "HP laptop with AMD Ryzen 7 processor, 16GB RAM and 512GB SSD. Suitable for software development."
    ]

    try:
        print("\nConnecting to Pinecone...")
        client = load_pinecone()
        print("Connected successfully.")

        print("\nOriginal query:")
        print(query)

        print("\nReranking candidate documents...")
        results = rerank_documents(
            client,
            query,
            documents,
            top_n=TOP_K
        )

        print("\nRERANKED RESULTS")
        print("=" * 60)

        for position, result in enumerate(results, start=1):
            document = result.document

            if isinstance(document, dict):
                document_text = document.get("text", str(document))
            else:
                document_text = document.text

            print(f"\nRank: {position}")
            print(f"Original index: {result.index}")
            print(f"Relevance score: {result.score:.4f}")
            print(f"Laptop: {document_text}")
            print("-" * 60)

    except Exception as error:
        print(f"\nPinecone reranking failed: {error}")


if __name__ == "__main__":
    main()
