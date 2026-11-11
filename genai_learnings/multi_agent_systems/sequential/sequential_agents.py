
from langchain.agents import create_agent
from langchain_ollama import ChatOllama



model = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)



research_agent = create_agent(
    model=model,
    tools=[],
    system_prompt="""
    You are a research agent.

    Analyze the topic provided by the user and provide:
    - Important key points
    - Benefits or challenges
    - Practical examples
    - Useful information for a blog

    Return organized research notes.
    """
)



writer_agent = create_agent(
    model=model,
    tools=[],
    system_prompt="""
    You are a professional blog writer.

    Use the research notes provided to write
    a beginner-friendly and engaging blog.

    Include:
    - An attractive title
    - Introduction
    - Main content with headings
    - Conclusion
    """
)



reviewer_agent = create_agent(
    model=model,
    tools=[],
    system_prompt="""
    You are a blog reviewer.

    Review the given blog for:
    - Clarity
    - Grammar
    - Readability
    - Repetition
    - Logical flow

    Correct the issues and return the improved final blog.
    """
)



topic = input("Enter your blog topic: ").strip()

if not topic:
    print("Please enter a valid topic.")
    exit()



print("\nSTEP 1: RESEARCH AGENT")

research_result = research_agent.invoke({
    "messages": [
        {"role": "user", "content": topic}
    ]
})

research_output = research_result["messages"][-1].content

print(research_output)


print("\nSTEP 2: WRITER AGENT")

writer_result = writer_agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": f"Write a blog using these research notes:\n{research_output}"
        }
    ]
})

writer_output = writer_result["messages"][-1].content

print(writer_output)


print("\nSTEP 3: REVIEWER AGENT")

review_result = reviewer_agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": f"Review and improve this blog:\n{writer_output}"
        }
    ]
})

final_blog = review_result["messages"][-1].content

print("\nFINAL BLOG:")
print(final_blog)
