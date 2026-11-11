
import json
import ollama


MODEL_NAME = "llama3.2:3b"

NUMBER_OF_QUERIES = 3


SYSTEM_PROMPT = """
You are a multi-query generation assistant for an Indian
laptop discovery application.

Your task is to generate alternative search queries based
on the user's original laptop requirement.

Return valid JSON using exactly this structure:

{
    "queries": [
        "First alternative search query",
        "Second alternative search query",
        "Third alternative search query"
    ]
}

Rules:

1. Generate exactly 3 alternative queries.
2. Preserve the original user's intent.
3. Explore different search perspectives.
4. Use related technical terminology where relevant.
5. Do not invent hardware specifications.
6. Do not introduce new requirements.
7. Preserve explicitly mentioned brand, budget,
   RAM, processor and GPU requirements.
8. Each query must be independently understandable.
9. Do not recommend specific laptop models.
10. Return valid JSON only.
"""


def generate_queries(user_query):
    """Generate multiple alternative search queries."""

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
            "temperature": 0.3
        }
    )

    result = json.loads(response["message"]["content"])

    queries = result.get("queries")

    if not isinstance(queries, list):
        raise ValueError("LLM did not return a query list.")

    if len(queries) != NUMBER_OF_QUERIES:
        raise ValueError("LLM did not generate exactly 3 queries.")

    if not all(isinstance(query, str) and query.strip() for query in queries):
        raise ValueError("One or more generated queries are invalid.")

    return queries


def main():
    print("MULTI-QUERY GENERATION")
    print("=" * 55)

    original_query = input("\nEnter your laptop requirement: ")

    print("\nGenerating alternative queries using Ollama...")

    queries = generate_queries(original_query)

    print("\nOriginal Query:")
    print(original_query)

    print("\nGenerated Alternative Queries:")
    print("=" * 55)

    for index, query in enumerate(queries, start=1):
        print(f"\nQuery {index}:")
        print(query)

    print("\n" + "=" * 55)
    print(f"Total alternative queries generated: {len(queries)}")


if __name__ == "__main__":
    main()
