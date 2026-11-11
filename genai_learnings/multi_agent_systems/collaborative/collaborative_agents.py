
from concurrent.futures import ThreadPoolExecutor

from langchain.agents import create_agent
from langchain_ollama import ChatOllama


# 1. Initialize the local LLM

model = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


# 2. Create the Developer Agent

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


# 3. Create the Code Reviewer Agent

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


# 4. Create the Security Agent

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


# 5. Get dynamic coding requirement

coding_requirement = input(
    "What Python program should we build? "
).strip()


if not coding_requirement:
    print("Please enter a valid coding requirement.")
    exit()


# 6. Developer creates the initial code

print("\nSTEP 1: DEVELOPER AGENT CREATING CODE")

initial_result = developer_agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": coding_requirement
        }
    ]
})

initial_code = initial_result["messages"][-1].content

print("\nINITIAL CODE:")
print(initial_code)


# 7. Reviewer and Security Agent review the same code

print("\nSTEP 2: REVIEW AGENTS ANALYZING CODE")

with ThreadPoolExecutor(max_workers=2) as executor:

    reviewer_future = executor.submit(
        reviewer_agent.invoke,
        {
            "messages": [
                {
                    "role": "user",
                    "content": f"""
                    Review this Python code:

                    {initial_code}
                    """
                }
            ]
        }
    )

    security_future = executor.submit(
        security_agent.invoke,
        {
            "messages": [
                {
                    "role": "user",
                    "content": f"""
                    Perform a security review of this Python code:

                    {initial_code}
                    """
                }
            ]
        }
    )

    review_feedback = reviewer_future.result()["messages"][-1].content

    security_feedback = security_future.result()["messages"][-1].content


print("\nCODE REVIEWER FEEDBACK:")
print(review_feedback)

print("\nSECURITY AGENT FEEDBACK:")
print(security_feedback)


# 8. Developer incorporates both reviews

print("\nSTEP 3: DEVELOPER IMPROVING CODE")

improved_result = developer_agent.invoke({
    "messages": [
        {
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
        }
    ]
})

final_code = improved_result["messages"][-1].content


# 9. Display the collaborative result

print("\n========== FINAL IMPROVED CODE ==========")

print(final_code)

print("\n========== COLLABORATION COMPLETED ==========")
