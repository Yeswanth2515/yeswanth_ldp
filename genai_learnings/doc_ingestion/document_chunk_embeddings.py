
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer


loader = TextLoader("sample_document.txt", encoding="utf-8")
documents = loader.load()


splitter = RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=20
)

chunks = splitter.split_documents(documents)

print("Number of chunks:", len(chunks))


model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")


chunk_texts = [chunk.page_content for chunk in chunks]


embeddings = model.encode(chunk_texts)


print("\nEmbedding matrix shape:", embeddings.shape)

for i, (chunk, embedding) in enumerate(zip(chunks, embeddings), start=1):
    print(f"\n--- Chunk {i} ---")
    print("Text:", chunk.page_content)
    print("Vector dimensions:", len(embedding))
    print("First five values:", embedding[:5])
    print("Metadata:", chunk.metadata)
