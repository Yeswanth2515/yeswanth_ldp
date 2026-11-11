
import ollama

problem = """
A shopkeeper has 40 pens.
He sells 12 pens in the morning and buys 8 new pens in the afternoon.
He then sells half of his remaining pens.
How many pens does he have at the end?
"""

prompt = f"""
Solve the following problem in clear, numbered steps.
Show the calculation for each step.
Then provide the final answer separately.

Problem:
{problem}
"""

response = ollama.chat(
    model="llama3.2:3b",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ],
    options={
        "temperature": 0.2,
        "num_predict": 150
    }
)

print("Problem:")
print(problem)

print("CoT response:")
print(response.message.content)
