
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

prompt_template = ChatPromptTemplate.from_template(
    "Explain {topic} in simple terms with {number} example."
)

prompt = prompt_template.invoke({
    "topic": "context window",
    "number": 3
})


response = llm.invoke(prompt)

print(response.content)
