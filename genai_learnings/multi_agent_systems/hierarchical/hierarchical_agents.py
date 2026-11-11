
from concurrent.futures import ThreadPoolExecutor

from langchain.agents import create_agent
from langchain_ollama import ChatOllama



model = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


# 2.Sales Worker Agents

sales_agent = create_agent(
    model=model,
    tools=[],
    system_prompt="""
    You are a sales analysis specialist.

    Analyze the business information and identify:
    - Sales performance
    - Popular products
    - Sales trends
    - Suggestions to improve sales

    Return a clear sales report.
    """
)


revenue_agent = create_agent(
    model=model,
    tools=[],
    system_prompt="""
    You are a revenue analysis specialist.

    Analyze the business information and identify:
    - Revenue performance
    - Revenue trends
    - Possible reasons for revenue changes
    - Suggestions to improve revenue

    Return a clear revenue report.
    """
)


# 3. Create Customer Worker Agents

feedback_agent = create_agent(
    model=model,
    tools=[],
    system_prompt="""
    You are a customer feedback specialist.

    Analyze the business information and identify:
    - Positive customer feedback
    - Negative customer feedback
    - Common customer concerns
    - Suggestions to improve satisfaction

    Return a clear feedback report.
    """
)


support_agent = create_agent(
    model=model,
    tools=[],
    system_prompt="""
    You are a customer support specialist.

    Analyze the business information and identify:
    - Common support issues
    - Frequently reported problems
    - Possible causes
    - Suggestions to improve customer support

    Return a clear support report.
    """
)


# 4. Create the Sales Supervisor

sales_supervisor = create_agent(
    model=model,
    tools=[],
    system_prompt="""
    You are a Sales Department Supervisor.

    You coordinate the Sales Agent and Revenue Agent.

    Your responsibilities:
    - Understand the sales department task.
    - Prepare instructions for both workers.
    - Review their findings.
    - Combine their reports into one sales department report.

    Return the final department report.
    """
)


# 5. Create the Customer Supervisor

customer_supervisor = create_agent(
    model=model,
    tools=[],
    system_prompt="""
    You are a Customer Department Supervisor.

    You coordinate the Feedback Agent and Support Agent.

    Your responsibilities:
    - Understand the customer department task.
    - Prepare instructions for both workers.
    - Review their findings.
    - Combine their reports into one customer department report.

    Return the final department report.
    """
)


# 6. Create the Main Supervisor

main_supervisor = create_agent(
    model=model,
    tools=[],
    system_prompt="""
    You are the Main Business Supervisor.

    You coordinate the Sales Supervisor and Customer Supervisor.

    Your responsibilities:
    - Understand the overall business request.
    - Divide it into sales and customer responsibilities.
    - Give instructions to both department supervisors.
    - Combine their department reports.
    - Prepare a complete business analysis.

    Present the final report with clear headings and recommendations.
    """
)


# 7. Get dynamic input from the user

print("Enter your e-commerce business information.")
print("Press Enter on an empty line when finished.")

business_information = []

while True:
    line = input()

    if not line.strip():
        break

    business_information.append(line.strip())


business_data = "\n".join(business_information)

if not business_data:
    print("Please provide business information.")
    exit()


# 8. Main Supervisor prepares department instructions

print("\nSTEP 1: MAIN SUPERVISOR ANALYZING REQUEST")

main_result = main_supervisor.invoke({
    "messages": [
        {
            "role": "user",
            "content": f"""
            Analyze this business information.

            {business_data}

            Prepare separate instructions for:
            1. Sales Department Supervisor
            2. Customer Department Supervisor
            """
        }
    ]
})

main_instructions = main_result["messages"][-1].content

print(main_instructions)


# 9. Department supervisors delegate to their workers

print("\nSTEP 2: DEPARTMENT SUPERVISORS DELEGATING WORK")


def run_department(
    supervisor,
    worker_one,
    worker_two,
    department_name
):

    # Supervisor prepares worker instructions

    instructions = supervisor.invoke({
        "messages": [
            {
                "role": "user",
                "content": f"""
                Analyze this {department_name} department task.

                Business Information:
                {business_data}

                Main Supervisor Instructions:
                {main_instructions}

                Prepare clear instructions for your two workers.
                """
            }
        ]
    })

    worker_instructions = instructions["messages"][-1].content

    # Both workers execute concurrently

    with ThreadPoolExecutor(max_workers=2) as executor:

        future_one = executor.submit(
            worker_one.invoke,
            {
                "messages": [
                    {
                        "role": "user",
                        "content": f"""
                        Business Information:
                        {business_data}

                        Department Instructions:
                        {worker_instructions}
                        """
                    }
                ]
            }
        )

        future_two = executor.submit(
            worker_two.invoke,
            {
                "messages": [
                    {
                        "role": "user",
                        "content": f"""
                        Business Information:
                        {business_data}

                        Department Instructions:
                        {worker_instructions}
                        """
                    }
                ]
            }
        )

        result_one = future_one.result()["messages"][-1].content
        result_two = future_two.result()["messages"][-1].content

    # Department supervisor combines worker reports

    department_result = supervisor.invoke({
        "messages": [
            {
                "role": "user",
                "content": f"""
                Combine these two worker reports into one
                {department_name} department report.

                WORKER ONE REPORT:
                {result_one}

                WORKER TWO REPORT:
                {result_two}
                """
            }
        ]
    })

    return department_result["messages"][-1].content


# 10. Execute both departments

print("\nSTEP 3: DEPARTMENTS EXECUTING")

with ThreadPoolExecutor(max_workers=2) as executor:

    sales_future = executor.submit(
        run_department,
        sales_supervisor,
        sales_agent,
        revenue_agent,
        "Sales"
    )

    customer_future = executor.submit(
        run_department,
        customer_supervisor,
        feedback_agent,
        support_agent,
        "Customer"
    )

    sales_report = sales_future.result()
    customer_report = customer_future.result()


# 11. Main Supervisor prepares the final report

print("\nSTEP 4: MAIN SUPERVISOR PREPARING FINAL REPORT")

final_result = main_supervisor.invoke({
    "messages": [
        {
            "role": "user",
            "content": f"""
            Prepare the final e-commerce business analysis.

            ORIGINAL BUSINESS INFORMATION:
            {business_data}

            SALES DEPARTMENT REPORT:
            {sales_report}

            CUSTOMER DEPARTMENT REPORT:
            {customer_report}

            Combine both department reports into a complete
            business analysis with recommendations.
            """
        }
    ]
})


# 12. Display final report

print("\n========== FINAL BUSINESS ANALYSIS ==========")

print(final_result["messages"][-1].content)

print("\n========== ANALYSIS COMPLETED ==========")
