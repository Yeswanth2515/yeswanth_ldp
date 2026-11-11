
import ollama

model = "llama3.2:3b"

complaint = """
My order arrived three days late, and the keyboard box was damaged.
"""


extraction_prompt = f"""
Identify the main issues in this customer complaint.
Return a short bullet list of the issues only.

Complaint:
{complaint}
"""

step1_response = ollama.chat(
    model=model,
    messages=[
        {"role": "user", "content": extraction_prompt}
    ],
    options={"temperature": 0.2, "num_predict": 100}
)

issues = step1_response.message.content

print("STEP 1 - Extracted Issues:")
print(issues)



sentiment_prompt = f"""
Classify the sentiment as Positive, Negative, or Neutral.

Consider these customer issues:
{issues}

Return only the sentiment label.
"""

step2_response = ollama.chat(
    model=model,
    messages=[
        {"role": "user", "content": sentiment_prompt}
    ],
    options={"temperature": 0.2, "num_predict": 20}
)

sentiment = step2_response.message.content.strip()

print("\nSTEP 2 - Sentiment:")
print(sentiment)



reply_prompt = f"""
Write a short, professional and empathetic customer-support reply.

Customer complaint:
{complaint}

Identified issues:
{issues}

Sentiment:
{sentiment}

Acknowledge the problems and offer help.
Do not claim that a refund or replacement has already been approved.
"""

step3_response = ollama.chat(
    model=model,
    messages=[
        {"role": "user", "content": reply_prompt}
    ],
    options={"temperature": 0.4, "num_predict": 120}
)

reply = step3_response.message.content

print("\nSTEP 3 - Customer Support Reply:")
print(reply)
