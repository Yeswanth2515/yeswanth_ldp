from pathlib import Path
from langchain.agents import create_agent
from langchain_core.tools import tool
from langchain_core.documents import Document
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


BASE_DIR = Path(__file__).parent
PDF_PATH = BASE_DIR / "data" / "nvidia_annual_report.pdf"

loader = PyPDFLoader(str(PDF_PATH))
documents = loader.load()
print(f"Loaded {len(documents)} pages.")


text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
)
chunks = text_splitter.split_documents(documents)
print(f"Created {len(chunks)} chunks.")


embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)


vector_store = InMemoryVectorStore(embeddings)
batch_size = 20
for start in range(0, len(chunks), batch_size):
    batch = chunks[start:start + batch_size]
    vector_store.add_documents(batch)
    print(
        f"Embedded {min(start + batch_size, len(chunks))}"
        f"/{len(chunks)} chunks"
    )
print("Documents added to vector store.")


@tool
def search_document(query: str) -> str:
    """
    Search the NVIDIA annual report for information
    relevant to the user's question.
    """
    results = vector_store.similarity_search(
        query,
        k=4,
    )
    if not results:
        return "No relevant information was found."
    formatted_results = []
    for result in results:
        page = result.metadata.get("page", "unknown")
        formatted_results.append(
            f"[Page {page + 1}]\n{result.page_content}"
        )
    return "\n\n---\n\n".join(formatted_results)


model = ChatOllama(
    model="llama3.2:3b",
    temperature=0,
)


agent = create_agent(
    model=model,
    tools=[search_document],
    system_prompt="""
You are a conversational document question-answering agent.

Your job is to answer questions using the NVIDIA annual report
provided through the search_document tool.

Rules:

1. Use the search_document tool whenever the question requires
   information from the document.

2. Use previous conversation context to understand follow-up
   questions.

3. Do not invent information that is not supported by the document.

4. If the document does not contain the answer, clearly say so.

5. Give concise and clear answers.

6. When useful, mention the page number from the retrieved content.
""",
)


messages = []

print("\nConversational NVIDIA QA Agent")
print("Type 'exit' to stop.\n")


while True:

    user_input = input("You: ")
    if user_input.lower() == "exit":
        print("Goodbye!")
        break
    messages.append(
        {
            "role": "user",
            "content": user_input,
        }
    )
    result = agent.invoke(
        {
            "messages": messages
        }
    )
    messages = result["messages"]
    final_message = messages[-1]
    print(f"\nAgent: {final_message.content}\n")