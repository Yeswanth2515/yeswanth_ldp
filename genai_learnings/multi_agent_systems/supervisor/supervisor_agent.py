
from concurrent.futures import ThreadPoolExecutor

from langchain.agents import create_agent
from langchain_ollama import ChatOllama



model = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)



hotel_agent = create_agent(
    model=model,
    tools=[],
    system_prompt="""
    You are a hotel planning specialist.

    Based on the travel request and supervisor instructions:
    - Suggest suitable types of accommodation.
    - Consider the user's budget.
    - Explain which area would be convenient to stay in.
    - Provide approximate accommodation costs.

    Do not claim to have checked real-time hotel availability.
    """
)



places_agent = create_agent(
    model=model,
    tools=[],
    system_prompt="""
    You are a travel attractions specialist.

    Based on the travel request and supervisor instructions:
    - Suggest attractions and activities.
    - Organize suggestions across the requested number of days.
    - Consider the user's preferences.
    - Provide approximate activity costs where relevant.

    Do not claim to have verified current opening hours.
    """
)



budget_agent = create_agent(
    model=model,
    tools=[],
    system_prompt="""
    You are a travel budget specialist.

    Based on the travel request and supervisor instructions:
    - Estimate accommodation expenses.
    - Estimate food and transportation expenses.
    - Estimate activity expenses.
    - Calculate an approximate total.
    - Check whether the plan fits the user's budget.

    Clearly mention any assumptions.
    """
)



supervisor_agent = create_agent(
    model=model,
    tools=[],
    system_prompt="""
    You are a travel planning supervisor.

    You coordinate specialized travel planning agents.

    When preparing instructions:
    - Understand the user's travel requirements.
    - Prepare clear instructions for the Hotel Agent.
    - Prepare clear instructions for the Places Agent.
    - Prepare clear instructions for the Budget Agent.
    - Ensure all agents consider the same travel requirements.

    When preparing the final plan:
    - Combine all three agents' results.
    - Resolve inconsistencies where possible.
    - Present a day-wise itinerary.
    - Include accommodation suggestions.
    - Include approximate expenses.
    - Mention whether the budget is sufficient.

    Do not claim that suggestions or prices are verified in real time.
    """
)



destination = input("Enter your travel destination: ").strip()

days = input("How many days is your trip? ").strip()

budget = input("Enter your total budget (in INR): ").strip()

preferences = input(
    "Enter your travel preferences: "
).strip()


if not destination or not days or not budget:
    print("Please provide destination, duration and budget.")
    exit()


travel_request = f"""
Destination: {destination}
Duration: {days} days
Total Budget: INR {budget}
Preferences: {preferences if preferences else "No specific preferences"}
"""



print("\nSTEP 1: SUPERVISOR ANALYZING REQUEST")

planning_result = supervisor_agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": f"""
            Analyze this travel request and prepare separate,
            clear instructions for the three worker agents.

            {travel_request}
            """
        }
    ]
})

planning_instructions = planning_result["messages"][-1].content

print(planning_instructions)



print("\nSTEP 2: WORKER AGENTS EXECUTING")

with ThreadPoolExecutor(max_workers=3) as executor:

    hotel_future = executor.submit(
        hotel_agent.invoke,
        {
            "messages": [
                {
                    "role": "user",
                    "content": f"""
                    Travel request:
                    {travel_request}

                    Supervisor instructions:
                    {planning_instructions}
                    """
                }
            ]
        }
    )

    places_future = executor.submit(
        places_agent.invoke,
        {
            "messages": [
                {
                    "role": "user",
                    "content": f"""
                    Travel request:
                    {travel_request}

                    Supervisor instructions:
                    {planning_instructions}
                    """
                }
            ]
        }
    )

    budget_future = executor.submit(
        budget_agent.invoke,
        {
            "messages": [
                {
                    "role": "user",
                    "content": f"""
                    Travel request:
                    {travel_request}

                    Supervisor instructions:
                    {planning_instructions}
                    """
                }
            ]
        }
    )

    hotel_output = hotel_future.result()["messages"][-1].content
    places_output = places_future.result()["messages"][-1].content
    budget_output = budget_future.result()["messages"][-1].content



print("\nSTEP 3: SUPERVISOR PREPARING FINAL PLAN")

final_result = supervisor_agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": f"""
            Prepare a complete travel plan using these results.

            ORIGINAL REQUEST:
            {travel_request}

            HOTEL AGENT RESULT:
            {hotel_output}

            PLACES AGENT RESULT:
            {places_output}

            BUDGET AGENT RESULT:
            {budget_output}

            Combine the results into one practical,
            day-wise travel itinerary.
            """
        }
    ]
})

final_plan = final_result["messages"][-1].content



print("\n========== FINAL TRAVEL PLAN ==========")

print(final_plan)

print("\n========== PLANNING COMPLETED ==========")
