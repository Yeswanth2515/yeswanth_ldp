from concurrent.futures import ThreadPoolExecutor

from langchain.agents import create_agent

from agents.common import extract_content, get_llm


model = get_llm()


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

sales_supervisor = create_agent(
    model=model,
    tools=[],
    system_prompt="""
    You are a Sales Department Supervisor.

    You coordinate the Sales Agent and Revenue Agent.
    Prepare instructions for both workers, review their findings,
    and combine their reports into one sales department report.
    """
)

customer_supervisor = create_agent(
    model=model,
    tools=[],
    system_prompt="""
    You are a Customer Department Supervisor.

    You coordinate the Feedback Agent and Support Agent.
    Prepare instructions for both workers, review their findings,
    and combine their reports into one customer department report.
    """
)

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


def run_department(
    supervisor,
    worker_one,
    worker_two,
    department_name,
    business_data,
    main_instructions,
):
    instructions_result = supervisor.invoke({
        "messages": [{
            "role": "user",
            "content": f"""
            Analyze this {department_name} department task.

            Business Information:
            {business_data}

            Main Supervisor Instructions:
            {main_instructions}

            Prepare clear instructions for your two workers.
            """
        }]
    })
    worker_instructions = extract_content(instructions_result["messages"][-1])

    with ThreadPoolExecutor(max_workers=2) as executor:
        future_one = executor.submit(
            worker_one.invoke,
            {"messages": [{
                "role": "user",
                "content": f"Business Information:\n{business_data}\n\nDepartment Instructions:\n{worker_instructions}"
            }]}
        )
        future_two = executor.submit(
            worker_two.invoke,
            {"messages": [{
                "role": "user",
                "content": f"Business Information:\n{business_data}\n\nDepartment Instructions:\n{worker_instructions}"
            }]}
        )

        result_one = extract_content(future_one.result()["messages"][-1])
        result_two = extract_content(future_two.result()["messages"][-1])

    department_result = supervisor.invoke({
        "messages": [{
            "role": "user",
            "content": f"""
            Combine these two worker reports into one
            {department_name} department report.

            WORKER ONE REPORT:
            {result_one}

            WORKER TWO REPORT:
            {result_two}
            """
        }]
    })

    return {
        "instructions": worker_instructions,
        "worker_one": result_one,
        "worker_two": result_two,
        "department": extract_content(department_result["messages"][-1]),
    }


def run_hierarchical(business_data: str) -> dict:
    """Run Main Supervisor -> Department Supervisors -> Workers."""

    business_data = business_data.strip()
    if not business_data:
        raise ValueError("Please provide business information.")

    main_result = main_supervisor.invoke({
        "messages": [{
            "role": "user",
            "content": f"""
            Analyze this business information.

            {business_data}

            Prepare separate instructions for:
            1. Sales Department Supervisor
            2. Customer Department Supervisor
            """
        }]
    })
    main_instructions = extract_content(main_result["messages"][-1])

    with ThreadPoolExecutor(max_workers=2) as executor:
        sales_future = executor.submit(
            run_department,
            sales_supervisor, sales_agent, revenue_agent,
            "Sales", business_data, main_instructions,
        )
        customer_future = executor.submit(
            run_department,
            customer_supervisor, feedback_agent, support_agent,
            "Customer", business_data, main_instructions,
        )

        sales = sales_future.result()
        customer = customer_future.result()

    final_result = main_supervisor.invoke({
        "messages": [{
            "role": "user",
            "content": f"""
            Prepare the final e-commerce business analysis.

            ORIGINAL BUSINESS INFORMATION:
            {business_data}

            SALES DEPARTMENT REPORT:
            {sales["department"]}

            CUSTOMER DEPARTMENT REPORT:
            {customer["department"]}

            Combine both department reports into a complete
            business analysis with recommendations.
            """
        }]
    })
    final_output = extract_content(final_result["messages"][-1])

    steps = [
        {"agent": "Main Supervisor — Delegation", "output": main_instructions},
        {"agent": "Sales Supervisor — Instructions", "output": sales["instructions"]},
        {"agent": "Sales Agent", "output": sales["worker_one"]},
        {"agent": "Revenue Agent", "output": sales["worker_two"]},
        {"agent": "Sales Supervisor — Department Report", "output": sales["department"]},
        {"agent": "Customer Supervisor — Instructions", "output": customer["instructions"]},
        {"agent": "Feedback Agent", "output": customer["worker_one"]},
        {"agent": "Support Agent", "output": customer["worker_two"]},
        {"agent": "Customer Supervisor — Department Report", "output": customer["department"]},
    ]

    return {
        "steps": steps,
        "final": {
            "agent": "Main Supervisor — Final Business Analysis",
            "output": final_output,
        },
    }


if __name__ == "__main__":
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
        raise SystemExit

    print(run_hierarchical(business_data)["final"]["output"])
