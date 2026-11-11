
from concurrent.futures import ThreadPoolExecutor

from langchain.agents import create_agent
from langchain_ollama import ChatOllama



model = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)



sentiment_agent = create_agent(
    model=model,
    tools=[],
    system_prompt="""
    You are a sentiment analysis agent.

    Analyze the customer reviews and identify:
    - Overall sentiment: Positive, Negative, or Neutral
    - Reasons behind the sentiment
    - Whether customers are generally satisfied

    Provide a clear analysis.
    """
)



feature_agent = create_agent(
    model=model,
    tools=[],
    system_prompt="""
    You are a product feature analysis agent.

    Analyze the customer reviews and identify:
    - Features customers appreciate
    - Features customers frequently mention
    - The product's main strengths

    Provide a clear analysis.
    """
)



complaint_agent = create_agent(
    model=model,
    tools=[],
    system_prompt="""
    You are a customer complaint analysis agent.

    Analyze the customer reviews and identify:
    - Common complaints
    - Product weaknesses
    - Areas that need improvement

    Provide a clear analysis.
    """
)



product_name = input("Enter product name: ").strip()

print("\nEnter customer reviews.")
print("Press Enter on an empty line when finished.")

reviews = []

while True:
    review = input()

    if not review.strip():
        break

    reviews.append(review.strip())


if not product_name or not reviews:
    print("Please provide a product name and at least one review.")
    exit()



review_text = "\n".join(reviews)

user_message = f"""
Product: {product_name}

Customer Reviews:
{review_text}
"""



print("\nRunning all three agents in parallel...")

with ThreadPoolExecutor(max_workers=3) as executor:

    sentiment_future = executor.submit(
        sentiment_agent.invoke,
        {"messages": [{"role": "user", "content": user_message}]}
    )

    feature_future = executor.submit(
        feature_agent.invoke,
        {"messages": [{"role": "user", "content": user_message}]}
    )

    complaint_future = executor.submit(
        complaint_agent.invoke,
        {"messages": [{"role": "user", "content": user_message}]}
    )


    sentiment_result = sentiment_future.result()
    feature_result = feature_future.result()
    complaint_result = complaint_future.result()



sentiment_output = sentiment_result["messages"][-1].content
feature_output = feature_result["messages"][-1].content
complaint_output = complaint_result["messages"][-1].content



print("\n========== PRODUCT REVIEW ANALYSIS ==========")

print("\n1. SENTIMENT ANALYSIS")
print(sentiment_output)

print("\n2. PRODUCT FEATURE ANALYSIS")
print(feature_output)

print("\n3. CUSTOMER COMPLAINT ANALYSIS")
print(complaint_output)

print("\n========== ANALYSIS COMPLETED ==========")
