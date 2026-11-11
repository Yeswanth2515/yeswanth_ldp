
import json
import numpy as np
from sentence_transformers import SentenceTransformer

DOCUMENTS_PATH = "data/prepared_laptops.jsonl"
EMBEDDINGS_PATH = "data/laptop_embeddings.npy"

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
BATCH_SIZE = 32


def load_documents():
    """Load prepared laptop documents from JSONL."""

    documents = []

    with open(DOCUMENTS_PATH, "r", encoding="utf-8") as file:
        for line in file:
            record = json.loads(line)
            documents.append(record["page_content"])

    return documents


def generate_embeddings(documents):
    """Convert documents into numerical vectors."""

    print(f"Loading embedding model: {MODEL_NAME}")

    model = SentenceTransformer(MODEL_NAME)

    print(f"Generating embeddings for {len(documents)} documents...")

    embeddings = model.encode(
        documents,
        batch_size=BATCH_SIZE,
        show_progress_bar=True,
        normalize_embeddings=True
    )

    return embeddings


def main():
    documents = load_documents()

    print(f"Total documents loaded: {len(documents)}")

    embeddings = generate_embeddings(documents)

    np.save(EMBEDDINGS_PATH, embeddings)

    print("\nEmbedding generation completed!")
    print(f"Embedding shape: {embeddings.shape}")
    print(f"Embedding dimensions: {embeddings.shape[1]}")
    print(f"Saved to: {EMBEDDINGS_PATH}")


if __name__ == "__main__":
    main()
