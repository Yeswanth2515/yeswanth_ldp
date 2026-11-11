from langchain.agents import create_agent

from agents.common import extract_content, get_llm


model = get_llm()


general_agent = create_agent(
    model=model,
    tools=[],
    system_prompt="""
    You are a general customer support agent.

    Analyze the customer's request and classify it into
    exactly one of these categories:

    BILLING:
    Payment problems, refunds, duplicate charges and invoices.

    TECHNICAL:
    Login problems, application errors and technical issues.

    GENERAL:
    General questions that do not belong to the above categories.

    Return your response in this exact format:

    CATEGORY: BILLING

    Replace BILLING with TECHNICAL or GENERAL when appropriate.

    Do not provide a detailed solution.
    """
)

billing_agent = create_agent(
    model=model,
    tools=[],
    system_prompt="""
    You are a billing support specialist.

    Handle customer issues related to:
    - Payments
    - Refunds
    - Duplicate charges
    - Invoices

    Understand the customer's problem and provide
    a helpful, professional response.

    Do not claim that you have processed an actual refund
    or accessed payment records.
    """
)

technical_agent = create_agent(
    model=model,
    tools=[],
    system_prompt="""
    You are a technical support specialist.

    Handle customer issues related to:
    - Login problems
    - Application errors
    - Website issues
    - Technical difficulties

    Understand the customer's problem and provide
    clear troubleshooting steps.

    Do not claim that you accessed the customer's account.
    """
)

general_response_agent = create_agent(
    model=model,
    tools=[],
    system_prompt="""
    You are a general customer support specialist.

    Answer general customer questions politely and clearly.

    If more information is needed, ask the customer
    a relevant follow-up question.
    """
)


def run_handoff(customer_request: str) -> dict:
    """Classify the request and hand it off to a specialist."""

    customer_request = customer_request.strip()
    if not customer_request:
        raise ValueError("Please enter a valid support request.")

    classification_result = general_agent.invoke({
        "messages": [{"role": "user", "content": customer_request}]
    })
    classification = extract_content(classification_result["messages"][-1])

    if "CATEGORY: BILLING" in classification.upper():
        selected_agent = billing_agent
        agent_name = "Billing Agent"
        category = "BILLING"
    elif "CATEGORY: TECHNICAL" in classification.upper():
        selected_agent = technical_agent
        agent_name = "Technical Agent"
        category = "TECHNICAL"
    else:
        selected_agent = general_response_agent
        agent_name = "General Response Agent"
        category = "GENERAL"

    final_result = selected_agent.invoke({
        "messages": [{"role": "user", "content": customer_request}]
    })
    final_output = extract_content(final_result["messages"][-1])

    return {
        "steps": [
            {
                "agent": "General Support Agent — Classification",
                "output": classification,
            },
            {
                "agent": f"{agent_name} — Handoff",
                "output": final_output,
            },
        ],
        "final": {
            "agent": "Handoff — Final Response",
            "output": final_output,
        },
    }


if __name__ == "__main__":
    customer_request = input("How can we help you today? ").strip()
    if not customer_request:
        print("Please enter a valid support request.")
        raise SystemExit

    print(run_handoff(customer_request)["final"]["output"])
