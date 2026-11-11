
from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(
    model="gemini-flash-lite-latest",
    temperature=0,
    timeout=30,
    max_retries=1
)

response = llm.invoke(
    "Explain what an LLM is in three simple sentences."
)

print(response.text)
