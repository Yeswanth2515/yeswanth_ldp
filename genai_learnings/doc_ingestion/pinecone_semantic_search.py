
import os
import time

from pinecone import Pinecone, DenseVectorQuery
from sentence_transformers import SentenceTransformer

pc = Pinecone(api_key=os.environ["PINECONE_API_KEY"])
index = pc.index("genai-document-search")

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

question = "How do Transformers process text?"
query_embedding = model.encode(question).tolist()

print("\nQuestion:", question)
print("Searching Pinecone...")

results = None

for attempt in range(10):
    results = index.documents.search(
        namespace="document-search",
        top_k=3,
        score_by=[
            DenseVectorQuery(
                field="embedding",
                values=query_embedding,
            )
        ],
        include_fields=["text", "source", "chunk_number"],
    )

    if results.matches:
        break

    time.sleep(1)


if not results.matches:
    print("No results found. Please check the uploaded records.")
else:
    print("\nMost relevant chunks:")

    for match in results.matches:
        print(f"\nScore: {match.score:.4f}")
        print("Text:", getattr(match, "text", ""))
        print("Source:", getattr(match, "source", ""))
        print("Chunk:", getattr(match, "chunk_number", ""))
