
import ollama


MODEL_NAME = "llama3.2:3b"


SYSTEM_PROMPT = """
You are a step-back query generation assistant for an
Indian laptop discovery application.

Your task is to generate one broader question based on
the user's original laptop requirement.

The broader question should focus on the underlying
concepts, capabilities or general requirements behind
the user's request.

STRICT RULES:

1. Generate exactly one broader question.
2. Preserve the user's underlying intent.
3. Focus on general requirements rather than specific
   laptop models.
4. Do not invent hardware specifications.
5. Do not introduce requirements that the user did
   not imply.
6. Do not include a specific budget unless it is
   necessary to understand the broader concept.
7. Do not recommend any laptop.
8. Return only the broader question.

Example:

Input:
I need a laptop for Python development and multitasking.

Output:
What hardware capabilities are important for
Python development and running multiple applications?

Example:

Input:
I need a gaming laptop with NVIDIA graphics.

Output:
What hardware capabilities are important for
modern laptop gaming?
"""


def generate_step_back_query(user_query):
    """Generate a broader question from the original query."""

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

    print("STEP-BACK QUERY GENERATION")
    print("=" * 60)

    original_query = input(
        "\nEnter your laptop requirement: "
    )

    print("\nGenerating broader question using Ollama...")

    step_back_query = generate_step_back_query(
        original_query
    )

    print("\nOriginal Query:")
    print(original_query)

    print("\nStep-Back Query:")
    print(step_back_query)


if __name__ == "__main__":
    main()
