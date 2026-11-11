
import ollama

prompt = """
Suggest three unique names for a small coffee shop.
Return only the three names as a numbered list.
"""

settings_to_test = [
    {"temperature": 0.1, "top_p": 1.0},
    {"temperature": 0.7, "top_p": 1.0},
    {"temperature": 1.2, "top_p": 1.0},
]

for settings in settings_to_test:
    print("\nSettings:", settings)

    response = ollama.chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        options={
            **settings,
            "num_predict": 100,
            "seed": 42,
        },
    )

    print(response.message.content)
