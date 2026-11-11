
from sentence_transformers import SentenceTransformer
import chromadb
import ollama

embedding_model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

client = chromadb.PersistentClient(path="chroma_db")

collection = client.get_collection(
    name="university_knowledge"
)

user_question = input("\nAsk your university question: ")

query_embedding = embedding_model.encode(user_question)

results = collection.query(
    query_embeddings=[query_embedding.tolist()],
    n_results=3,
)

retrieved_documents = results["documents"][0]
retrieved_metadata = results["metadatas"][0]

context = "\n\n".join(retrieved_documents)

prompt = f"""
You are a helpful university knowledge assistant.

Answer the student's question using only the university
information provided in the context.

Instructions:
1. Do not invent or assume information.
2. If the answer is not available in the context,
   clearly say that the university documents do not
   provide that information.
3. Give a clear and concise answer.

University Context:
{context}

Student Question:
{user_question}

Answer:
"""

response = ollama.chat(
    model="llama3.2:3b",
    messages=[
        {
            "role": "user",
            "content": prompt,
        }
    ],
)

print("\nUniversity Assistant:")
print(response["message"]["content"])

print("\nSources used:")

for metadata in retrieved_metadata:
    print("-", metadata["source"])
