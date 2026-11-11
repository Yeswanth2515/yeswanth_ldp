
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_ollama import ChatOllama
from document_search import search_company_policy
@tool
def multiply_numbers(a: int, b: int) -> int:
    """Multiply two numbers and return the result."""
    return a * b
model = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)
tools = [
    multiply_numbers,
    search_company_policy
]
agent = create_agent(
    model=model,
    tools=tools,
    system_prompt=(
        "You are a helpful question-answer assistant. "
        "Use multiply_numbers for multiplication questions. "
        "Use search_company_policy for company policy questions. "
        "Always use the retrieved tool result when answering policy questions. "
        "If the policy document does not contain the answer, say so."
    )
)

questions = [
    "How many paid leaves do employees receive?",
    "What is 125 multiplied by 8?"
]

for question in questions:
    print("\nUSER QUESTION:")
    print(question)
    result = agent.invoke({
        "messages": [
            {"role": "user", "content": question}
        ]
    })
    print("\nAGENT ANSWER:")
    print(result["messages"][-1].content)
    print("-" * 50)
