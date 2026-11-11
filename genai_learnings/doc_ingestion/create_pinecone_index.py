
import os
from pinecone import Pinecone

INDEX_NAME = "genai-document-search"


pc = Pinecone(api_key=os.environ["PINECONE_API_KEY"])


if pc.indexes.exists(INDEX_NAME):
    print(f"Index '{INDEX_NAME}' already exists.")
    index_info = pc.indexes.describe(INDEX_NAME)
else:
    print(f"Creating index: {INDEX_NAME}")

    index_info = pc.indexes.create(
        name=INDEX_NAME,
        schema={
            "fields": {
                "embedding": {
                    "type": "dense_vector",
                    "dimension": 384,
                    "metric": "cosine",
                }
            }
        },
        deployment={
            "deployment_type": "managed",
            "cloud": "aws",
            "region": "us-east-1",
        },
    )

print("Index name:", index_info.name)
print("Index status:", index_info.status.state)
print("Index ready:", index_info.status.ready)
