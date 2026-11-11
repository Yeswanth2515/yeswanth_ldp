
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_ollama import ChatOllama
from langchain_core.messages import ToolMessage


@tool
def multiply_numbers(a: int, b: int) -> int:
    """Multiply two numbers and return the result."""
    return a * b

model = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


agent = create_agent(
    model=model,
    tools=[multiply_numbers],
    system_prompt=(
        "You are a helpful assistant. "
        "When asked to multiply numbers, you MUST use "
        "the multiply_numbers tool. "
        "Use the tool result to provide your final answer."
    )
)



question = "What is 125 multiplied by 8?"

result = agent.invoke({
    "messages": [
        {"role": "user", "content": question}
    ]
})


print("\nUSER QUESTION:")
print(question)

print("\nAGENT EXECUTION:")

for message in result["messages"]:

    if getattr(message, "tool_calls", None):
        for tool_call in message.tool_calls:
            print(f"Tool selected: {tool_call['name']}")
            print(f"Tool arguments: {tool_call['args']}")

    elif isinstance(message, ToolMessage):
        print(f"Tool result: {message.content}")

    elif message.type == "ai" and message.content:
        print(f"Assistant: {message.content}")
