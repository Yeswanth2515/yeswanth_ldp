
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
import chromadb


loader = DirectoryLoader(
    "documents/",
    glob="*.txt",
    loader_cls=TextLoader,
    loader_kwargs={"encoding": "utf-8"},
)

documents = loader.load()

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=300,
    chunk_overlap=50,
)

chunks = text_splitter.split_documents(documents)

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

chunk_texts = [chunk.page_content for chunk in chunks]
embeddings = model.encode(chunk_texts)

client = chromadb.PersistentClient(path="chroma_db")

collection = client.get_or_create_collection(
    name="university_knowledge"
)

ids = [f"chunk_{i}" for i in range(len(chunks))]

metadatas = [
    {"source": chunk.metadata["source"]}
    for chunk in chunks
]

collection.upsert(
    ids=ids,
    documents=chunk_texts,
    embeddings=embeddings.tolist(),
    metadatas=metadatas,
)

print("Total chunks stored:", collection.count())

print("\nStored records:")
results = collection.get(
    limit=5,
    include=["documents", "metadatas"],
)

for i in range(len(results["ids"])):
    print("\nID:", results["ids"][i])
    print("Document:", results["documents"][i])
    print("Metadata:", results["metadatas"][i])
