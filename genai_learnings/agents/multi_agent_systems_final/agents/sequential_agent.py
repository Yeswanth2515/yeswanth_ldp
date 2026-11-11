from langchain.agents import create_agent

from agents.common import extract_content, get_llm


model = get_llm()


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


def run_sequential(topic: str) -> dict:
    """Run Research -> Writer -> Reviewer."""

    topic = topic.strip()
    if not topic:
        raise ValueError("Please enter a valid blog topic.")

    research_result = research_agent.invoke({
        "messages": [{"role": "user", "content": topic}]
    })
    research_output = extract_content(research_result["messages"][-1])

    writer_result = writer_agent.invoke({
        "messages": [{
            "role": "user",
            "content": f"Write a blog using these research notes:\n{research_output}"
        }]
    })
    writer_output = extract_content(writer_result["messages"][-1])

    review_result = reviewer_agent.invoke({
        "messages": [{
            "role": "user",
            "content": f"Review and improve this blog:\n{writer_output}"
        }]
    })
    final_blog = extract_content(review_result["messages"][-1])

    return {
        "steps": [
            {"agent": "Research Agent", "output": research_output},
            {"agent": "Writer Agent", "output": writer_output},
        ],
        "final": {
            "agent": "Reviewer Agent — Final Response",
            "output": final_blog,
        },
    }


if __name__ == "__main__":
    topic = input("Enter your blog topic: ").strip()
    if not topic:
        print("Please enter a valid topic.")
        raise SystemExit

    print("\nFINAL BLOG:")
    print(run_sequential(topic)["final"]["output"])
