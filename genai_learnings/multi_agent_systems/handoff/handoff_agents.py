
from langchain.agents import create_agent
from langchain_ollama import ChatOllama


# 1. Initialize the local LLM

model = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


# 2. Create the General Support Agent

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


# 3. Create the Billing Agent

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


# 4. Create the Technical Agent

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


# 5. Create the General Response Agent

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


# 6. Get the customer's request

customer_request = input(
    "How can we help you today? "
).strip()


if not customer_request:
    print("Please enter a valid support request.")
    exit()


# 7. General Agent analyzes the request

print("\nGENERAL SUPPORT AGENT: Analyzing request...")

classification_result = general_agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": customer_request
        }
    ]
})

classification = classification_result["messages"][-1].content

print("\nCLASSIFICATION:")
print(classification)


# 8. Handoff based on the classification

if "CATEGORY: BILLING" in classification.upper():

    print("\nHANDOFF: Transferring to Billing Agent...")

    selected_agent = billing_agent
    agent_name = "BILLING AGENT"

elif "CATEGORY: TECHNICAL" in classification.upper():

    print("\nHANDOFF: Transferring to Technical Agent...")

    selected_agent = technical_agent
    agent_name = "TECHNICAL AGENT"

else:

    print("\nHANDOFF: Transferring to General Response Agent...")

    selected_agent = general_response_agent
    agent_name = "GENERAL RESPONSE AGENT"


# 9. Selected agent handles the request

print(f"\n{agent_name}: Handling customer request...")

final_result = selected_agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": customer_request
        }
    ]
})


# 10. Display the final response

print("\n========== CUSTOMER SUPPORT RESPONSE ==========")

print(final_result["messages"][-1].content)

print("\n========== SUPPORT REQUEST COMPLETED ==========")
