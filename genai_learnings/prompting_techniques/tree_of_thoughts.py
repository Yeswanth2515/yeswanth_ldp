
import ollama

model = "llama3.2:3b"

trip_requirements = """
Destination: Goa
Duration: 3 days
Total budget: Rs. 10,000 per person
Interests: Beaches, sightseeing, and local food
"""

prompt = f"""
Act as a travel planner and solve this problem
using a Tree-of-Thoughts-style approach.

Trip requirements:
{trip_requirements}

Follow these steps:

1. Generate three different Goa trip plans:
   A. North Goa focused
   B. South Goa focused
   C. A balanced itinerary with beaches and sightseeing

2. For each plan, describe:
   - Activities and attractions
   - Advantages
   - Disadvantages
   - Estimated budget breakdown

3. Compare the plans based on:
   - Staying within the budget
   - Variety of activities
   - Travel time between places
   - Overall trip experience

4. Select the best plan based on the requirements.

5. Present a practical 3-day itinerary for the selected plan.

Budget rules:
- Include accommodation, food, local transport, and activities.
- State your assumptions.
- Do not invent exact current prices.
- Make sure the estimated total does not exceed Rs. 10,000.

Keep the answer organized and easy to understand.
"""

response = ollama.chat(
    model=model,
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ],
    options={
        "temperature": 0.4,
        "num_predict": 700
    }
)

print("GOA TRIP PLANNER - TREE OF THOUGHTS")
print(response.message.content)
