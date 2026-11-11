
import json
import ollama

model = "llama3.2:3b"

message = """
Hello, I'm Priya. I bought a keyboard yesterday.
The keyboard cost 1500 rupees.
"""

schema = {
    "type": "object",
    "properties": {
        "customer_name": {"type": ["string", "null"]},
        "product": {"type": ["string", "null"]},
        "price": {"type": ["number", "null"]},
        "order_date": {"type": ["string", "null"]}
    },
    "required": [
        "customer_name",
        "product",
        "price",
        "order_date"
    ],
    "additionalProperties": False
}

response = ollama.chat(
    model=model,
    messages=[
        {
            "role": "system",
            "content": (
                "Extract information from the message. "
                "Use null when a field is missing. "
                "Preserve relative dates such as 'yesterday'."
            )
        },
        {
            "role": "user",
            "content": message
        }
    ],
    format=schema,
    options={"temperature": 0}
)


data = json.loads(response.message.content)

print("Structured output:")
print(json.dumps(data, indent=2))

print("\nAccessing individual fields:")
print("Customer:", data["customer_name"])
print("Product:", data["product"])
print("Price:", data["price"])
print("Order date:", data["order_date"])
