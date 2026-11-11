
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter


loader = TextLoader("sample_document.txt", encoding="utf-8")
documents = loader.load()


splitter = CharacterTextSplitter(
    separator=" ",
    chunk_size=100,
    chunk_overlap=20
)

# 3. Split the document
chunks = splitter.split_documents(documents)

# 4. Display the chunks
print("Number of chunks:", len(chunks))

for i, chunk in enumerate(chunks, start=1):
    print(f"\n--- Chunk {i} ---")
    print(chunk.page_content)
    print("Metadata:", chunk.metadata)
