
import json
import ollama


MODEL_NAME = "llama3.2:3b"

NUMBER_OF_QUERIES = 4


SYSTEM_PROMPT = """
You are a query decomposition assistant.

Break the CURRENT user's laptop requirement into
exactly four smaller search queries.

Return valid JSON using this structure:

{
    "queries": [
        "First subquery",
        "Second subquery",
        "Third subquery",
        "Fourth subquery"
    ]
}

STRICT RULES:

1. Use ONLY requirements explicitly present in the
   CURRENT user message.
2. Do not reuse requirements from previous examples
   or conversations.
3. Do not invent RAM, CPU, GPU, storage or other
   hardware specifications.
4. Do not assume what hardware is required for a
   particular use case.
5. Preserve every explicit constraint.
6. Separate different use cases into meaningful
   subqueries.
7. Every subquery must be independently understandable.
8. Do not create alternative versions of the same query.
9. Generate exactly four subqueries.
10. Return valid JSON only.

If the user mentions a budget, make one subquery
for that budget.

Use the remaining subqueries to cover the user's
explicitly mentioned use cases.

Never add hardware requirements that the user
has not mentioned.
"""


def decompose_query(user_query):
    """Break a complex query into smaller subqueries."""

    response = ollama.chat(
        model=MODEL_NAME,
        format="json",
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

    result = json.loads(
        response["message"]["content"]
    )

    queries = result.get("queries")

    if not isinstance(queries, list):
        raise ValueError(
            "LLM did not return a valid query list."
        )

    if len(queries) != NUMBER_OF_QUERIES:
        raise ValueError(
            "LLM did not generate exactly four subqueries."
        )

    if not all(
        isinstance(query, str) and query.strip()
        for query in queries
    ):
        raise ValueError(
            "One or more generated subqueries are invalid."
        )

    return queries


def main():

    print("QUERY DECOMPOSITION")
    print("=" * 60)

    original_query = input(
        "\nEnter your laptop requirement: "
    )

    print("\nDecomposing the original query using Ollama...")

    subqueries = decompose_query(original_query)

    print("\nOriginal Query:")
    print(original_query)

    print("\nGenerated Subqueries:")
    print("=" * 60)

    for index, query in enumerate(
        subqueries,
        start=1
    ):
        print(f"\nSubquery {index}:")
        print(query)

    print("\n" + "=" * 60)
    print(f"Total subqueries generated: {len(subqueries)}")


if __name__ == "__main__":
    main()
