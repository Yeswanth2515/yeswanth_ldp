from concurrent.futures import ThreadPoolExecutor

from langchain.agents import create_agent

from agents.common import extract_content, get_llm


model = get_llm()


developer_agent = create_agent(
    model=model,
    tools=[],
    system_prompt="""
    You are a Python developer.

    Your responsibilities:
    - Understand the user's coding requirement.
    - Write clean and readable Python code.
    - Follow Python best practices.
    - When given review feedback, improve your existing code.

    Return the complete Python code.
    Do not omit important parts.
    """
)

reviewer_agent = create_agent(
    model=model,
    tools=[],
    system_prompt="""
    You are an experienced Python code reviewer.

    Review the provided code for:
    - Logical correctness
    - Readability
    - Code quality
    - Error handling
    - Maintainability

    Identify problems and suggest improvements.

    Do not rewrite the entire program.
    Return specific, actionable review feedback.
    """
)

security_agent = create_agent(
    model=model,
    tools=[],
    system_prompt="""
    You are a Python application security specialist.

    Review the provided code for:
    - Security vulnerabilities
    - Unsafe input handling
    - Injection risks
    - Exposure of sensitive information
    - Other security weaknesses

    Suggest practical improvements.

    Do not rewrite the entire program.
    Return specific security review feedback.
    """
)


def run_collaborative(coding_requirement: str) -> dict:
    """Run Developer -> parallel reviews -> Developer revision."""

    coding_requirement = coding_requirement.strip()
    if not coding_requirement:
        raise ValueError("Please enter a valid coding requirement.")

    initial_result = developer_agent.invoke({
        "messages": [{"role": "user", "content": coding_requirement}]
    })
    initial_code = extract_content(initial_result["messages"][-1])

    with ThreadPoolExecutor(max_workers=2) as executor:
        reviewer_future = executor.submit(
            reviewer_agent.invoke,
            {"messages": [{
                "role": "user",
                "content": f"Review this Python code:\n\n{initial_code}"
            }]}
        )
        security_future = executor.submit(
            security_agent.invoke,
            {"messages": [{
                "role": "user",
                "content": f"Perform a security review of this Python code:\n\n{initial_code}"
            }]}
        )

        review_feedback = extract_content(reviewer_future.result()["messages"][-1])
        security_feedback = extract_content(security_future.result()["messages"][-1])

    improved_result = developer_agent.invoke({
        "messages": [{
            "role": "user",
            "content": f"""
            Improve your initial code using the following feedback.

            ORIGINAL REQUIREMENT:
            {coding_requirement}

            INITIAL CODE:
            {initial_code}

            CODE REVIEWER FEEDBACK:
            {review_feedback}

            SECURITY AGENT FEEDBACK:
            {security_feedback}

            Address relevant issues from both reviews.

            Return the complete improved Python code.
            """
        }]
    })
    final_code = extract_content(improved_result["messages"][-1])

    return {
        "steps": [
            {"agent": "Developer Agent — Initial Code", "output": initial_code},
            {"agent": "Code Reviewer Agent", "output": review_feedback},
            {"agent": "Security Agent", "output": security_feedback},
        ],
        "final": {
            "agent": "Developer Agent — Final Improved Code",
            "output": final_code,
        },
    }


if __name__ == "__main__":
    coding_requirement = input("What Python program should we build? ").strip()
    if not coding_requirement:
        print("Please enter a valid coding requirement.")
        raise SystemExit

    print(run_collaborative(coding_requirement)["final"]["output"])
