
import ollama

review = "The product is excellent, and it arrived earlier than expected."

prompt = f"""
Classify the following customer review as Positive, Negative, or Neutral.

Return only one label.

Review: {review}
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

print("Customer review:", review)
print("LLM classification:", response.message.content)
