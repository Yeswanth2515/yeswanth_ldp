
import ollama

review = """
I bought these wireless headphones last week.
The sound quality is excellent and the battery lasts
a long time. However, the ear cushions become
uncomfortable after wearing them for two hours.
The price was reasonable, and delivery was fast.
Overall, I like the headphones but wish they were
more comfortable for long listening sessions.
"""

prompt = f"""
Summarize the following customer review in exactly
two sentences. Include the main positive and negative
points. Do not add information that is not provided.

Review:
{review}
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
        "temperature": 0.9,
        "num_predict": 100,
        "top_p": 0.9,
        "top_k": 40,
        "repeat_penalty": 1.1,
        "seed": 42
    }
)

print("Original review:")
print(review)

print("\nGenerated summary:")
print(response.message.content)
