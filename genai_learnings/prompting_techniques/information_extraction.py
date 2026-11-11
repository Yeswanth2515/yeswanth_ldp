
import ollama
import json

message = """
Hi, I'm Rahul. I ordered a wireless mouse for ₹799
on 18 October 2026. My order number is ORD2048.
"""
# message = """
# Hello, I'm Priya. I bought a keyboard yesterday.
# """

prompt = f"""
Extract the following fields from the message:
customer_name, product, price, order_date, order_number.

Return only a valid JSON object.
Do not invent missing information.
Use null for any field that is not available.

Message:
{message}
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
        "temperature": 0.1,
        "num_predict": 150
    }
)

result = response.message.content

print("Original message:")
print(message)

print("\nLLM response:")
print(result)
