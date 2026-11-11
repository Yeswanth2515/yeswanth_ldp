
import ollama


MODEL_NAME = "llama3.2:3b"


SYSTEM_PROMPT = """
You are a query rewriting assistant for an Indian laptop
discovery application.

Rewrite the user's laptop search query into one clear,
retrieval-friendly query.

STRICT RULES:

1. Preserve the exact intent of the original query.
2. Never invent hardware specifications.
3. Never introduce RAM sizes, processor models, GPU types,
   storage capacities or prices unless the user mentions them.
4. Never add new use cases that the user did not mention.
5. You may expand informal expressions into relevant
   alternative search terms.
6. Do not remove or change any explicit requirements.
7. Do not recommend a particular laptop.
8. Return only the rewritten query.

Example:

Input:
I need a laptop for coding.

Output:
Laptop suitable for programming, software development
and running code editors and development environments.

Example:

Input:
I need an ASUS laptop under 80000 with 16GB RAM.

Output:
ASUS laptop priced below 80000 rupees with 16GB RAM.
"""


def rewrite_query(user_query):
    """Rewrite the original query without changing its intent."""

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": user_query
            }
        ],
        options={
            "temperature": 0
        }
    )

    return response["message"]["content"].strip()


def main():
    print("QUERY REWRITING")
    print("=" * 50)

    original_query = input("\nEnter your laptop requirement: ")

    print("\nRewriting your query...")

    rewritten_query = rewrite_query(original_query)

    print("\nOriginal Query:")
    print(original_query)

    print("\nRewritten Query:")
    print(rewritten_query)


if __name__ == "__main__":
    main()
