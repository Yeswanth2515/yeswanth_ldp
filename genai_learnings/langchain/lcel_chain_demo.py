
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

prompt_template = ChatPromptTemplate.from_template(
    "Explain {topic} in simple terms for a beginner. "
    "Give one practical example."
)

chain = prompt_template | llm

response = chain.invoke({
    "topic": "llm"
})

print(response.content)
