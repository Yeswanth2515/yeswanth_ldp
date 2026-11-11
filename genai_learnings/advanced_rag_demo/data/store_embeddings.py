
import json
import numpy as np
from pymilvus import MilvusClient

DOCUMENTS_PATH = "data/prepared_laptops.jsonl"
EMBEDDINGS_PATH = "data/laptop_embeddings.npy"
DATABASE_PATH = "data/laptops_milvus.db"

COLLECTION_NAME = "laptop_products"
BATCH_SIZE = 100


def load_data():
    """Load documents, metadata, and embeddings."""

    records = []

    with open(DOCUMENTS_PATH, "r", encoding="utf-8") as file:
        for line in file:
            records.append(json.loads(line))

    embeddings = np.load(EMBEDDINGS_PATH)

    if len(records) != len(embeddings):
        raise ValueError("Document and embedding counts do not match.")

    return records, embeddings


def create_database():
    """Connect to a local Milvus Lite database."""

    client = MilvusClient(uri=DATABASE_PATH)

    if client.has_collection(COLLECTION_NAME):
        client.drop_collection(COLLECTION_NAME)

    client.create_collection(
        collection_name=COLLECTION_NAME,
        dimension=384,
        primary_field_name="id",
        vector_field_name="vector",
        metric_type="COSINE",
        auto_id=False
    )

    return client


def insert_records(client, records, embeddings):
    """Insert laptop vectors and metadata into Milvus."""

    total_records = len(records)

    for start in range(0, total_records, BATCH_SIZE):
        end = min(start + BATCH_SIZE, total_records)

        batch = []

        for index in range(start, end):
            metadata = records[index]["metadata"]

            entity = {
                "id": index,
                "vector": embeddings[index].tolist(),
                "page_content": records[index]["page_content"],
                **metadata
            }

            batch.append(entity)

        client.insert(
            collection_name=COLLECTION_NAME,
            data=batch
        )

        print(f"Inserted records: {end}/{total_records}")


def main():
    print("Loading prepared laptop data...")

    records, embeddings = load_data()

    print(f"Documents loaded: {len(records)}")
    print(f"Embedding shape: {embeddings.shape}")

    print("\nConnecting to Milvus Lite...")

    client = create_database()

    print("Milvus collection created.")

    insert_records(client, records, embeddings)

    stats = client.get_collection_stats(
        collection_name=COLLECTION_NAME
    )

    print("\nDatabase preparation completed!")
    print(f"Collection: {COLLECTION_NAME}")
    print(f"Database: {DATABASE_PATH}")
    print(f"Stored record count: {stats['row_count']}")

    client.close()


if __name__ == "__main__":
    main()
