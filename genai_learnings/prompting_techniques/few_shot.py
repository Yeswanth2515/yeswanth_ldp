
import ollama

prompt = """
Classify each customer review as Positive, Negative, or Neutral.

Examples:

Review: "The product quality is excellent."
Label: Positive

Review: "The product arrived broken."
Label: Negative

Review: "The package arrived today."
Label: Neutral

Now classify this new review:

Review: "The delivery was late and the packaging was damaged."
Label:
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
        "num_predict": 30
    }
)

print("Few-shot classification:")
print(response.message.content)
