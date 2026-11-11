
from langchain_community.document_loaders import TextLoader


loader = TextLoader("sample_document.txt", encoding="utf-8")
documents = loader.load()

print("Number of documents:", len(documents))

for document in documents:
    print("\nDocument content:")
    print(document.page_content)

    print("\nMetadata:")
    print(document.metadata)
