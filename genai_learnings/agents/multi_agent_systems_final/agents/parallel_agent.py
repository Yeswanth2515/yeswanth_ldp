from concurrent.futures import ThreadPoolExecutor

from langchain.agents import create_agent

from agents.common import extract_content, get_llm


model = get_llm()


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


def run_parallel(user_message: str) -> dict:
    """Run Sentiment, Feature and Complaint agents concurrently."""

    user_message = user_message.strip()
    if not user_message:
        raise ValueError("Please provide a product name and customer reviews.")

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

        sentiment_output = extract_content(sentiment_future.result()["messages"][-1])
        feature_output = extract_content(feature_future.result()["messages"][-1])
        complaint_output = extract_content(complaint_future.result()["messages"][-1])

    combined = (
        f"Sentiment Analysis:\n{sentiment_output}\n\n"
        f"Product Feature Analysis:\n{feature_output}\n\n"
        f"Customer Complaint Analysis:\n{complaint_output}"
    )

    return {
        "steps": [
            {"agent": "Sentiment Agent", "output": sentiment_output},
            {"agent": "Feature Agent", "output": feature_output},
            {"agent": "Complaint Agent", "output": complaint_output},
        ],
        "final": {
            "agent": "Parallel Analysis — Final Response",
            "output": combined,
        },
    }


if __name__ == "__main__":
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
        raise SystemExit

    review_text = "\n".join(reviews)
    user_message = f"""
    Product: {product_name}

    Customer Reviews:
    {review_text}
    """

    print(run_parallel(user_message)["final"]["output"])
