
import ollama
import json

model = "llama3.2:3b"


def calculator(expression):
    allowed = set("0123456789+-*/(). ")

    if not expression or not set(expression) <= allowed:
        return {"error": "Unsupported expression"}

    try:

        result = eval(expression, {"__builtins__": {}}, {})
        return {"result": result}
    except Exception:
        return {"error": "Invalid calculation"}


question = """
I have Rs. 5000.
I spend Rs. 1250 on travel, Rs. 850 on food,
and Rs. 400 on sightseeing.
How much money remains?
"""


response = ollama.chat(
    model=model,
    messages=[
        {
            "role": "user",
            "content": f"""
            Answer this question by using the calculator tool.

            Question: {question}

            Return only valid JSON in this format:
            {{
                "tool": "calculator",
                "expression": "5000-1250-850-400"
            }}
            """
        }
    ],
    options={"temperature": 0, "num_predict": 100}
)

tool_request = json.loads(response.message.content)

print("Action selected by model:")
print(tool_request)


if tool_request.get("tool") == "calculator":
    observation = calculator(tool_request.get("expression", ""))
else:
    observation = {"error": "Unknown tool"}

print("\nObservation from tool:")
print(observation)

final_response = ollama.chat(
    model=model,
    messages=[
        {
            "role": "user",
            "content": f"""
            Original question: {question}
            Calculator observation: {json.dumps(observation)}

            Answer the original question using the calculator result.
            If the tool returned an error, explain that the calculation
            could not be completed.
            """
        }
    ],
    options={"temperature": 0.2, "num_predict": 100}
)

print("\nFinal answer:")
print(final_response.message.content)
