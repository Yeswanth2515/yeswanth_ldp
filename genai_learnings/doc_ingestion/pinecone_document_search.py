
import os

from pinecone import Pinecone
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer


pc = Pinecone(api_key=os.environ["PINECONE_API_KEY"])
index = pc.index("genai-document-search")

loader = TextLoader("sample_document.txt", encoding="utf-8")
documents = loader.load()


splitter = RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=20,
)
chunks = splitter.split_documents(documents)

print("Number of chunks:", len(chunks))


model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
chunk_texts = [chunk.page_content for chunk in chunks]
embeddings = model.encode(chunk_texts)

records = []

for i, (chunk, embedding) in enumerate(
    zip(chunks, embeddings), start=1
):
    records.append({
        "_id": f"chunk-{i}",
        "embedding": embedding.tolist(),
        "text": chunk.page_content,
        "source": chunk.metadata.get("source", "sample_document.txt"),
        "chunk_number": i,
    })


response = index.documents.upsert(
    namespace="document-search",
    documents=records,
)

print("Records submitted:", response.upserted_count)
print("Upload request completed.")
