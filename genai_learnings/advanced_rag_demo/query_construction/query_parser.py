
import json
import ollama


MODEL_NAME = "llama3.2:3b"


QUERY_SCHEMA = {
    "type": "object",
    "properties": {
        "semantic_query": {
            "type": "string"
        },
        "filters": {
            "type": "object",
            "properties": {
                "max_price": {
                    "type": ["integer", "null"]
                },
                "min_ram_gb": {
                    "type": ["integer", "null"]
                },
                "min_storage_gb": {
                    "type": ["integer", "null"]
                },
                "cpu_options": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "brand": {
                                "type": "string"
                            },
                            "family": {
                                "type": "string"
                            }
                        },
                        "required": ["brand", "family"],
                        "additionalProperties": False
                    }
                }
            },
            "required": [
                "max_price",
                "min_ram_gb",
                "min_storage_gb",
                "cpu_options"
            ],
            "additionalProperties": False
        }
    },
    "required": ["semantic_query", "filters"],
    "additionalProperties": False
}


def parse_query(user_query):
    """Convert a natural-language laptop query into structured data."""

    system_prompt = """
    You are a laptop requirement extraction assistant.

    Analyze the user's laptop request and return structured information.

    Rules:

    1. semantic_query:
       - Extract the intended laptop usage and general preferences.
       - Examples: programming, gaming, office work, portability.
       - Do not include exact numerical specifications here.

    2. max_price:
       - Extract the maximum budget in Indian Rupees.
       - For example, under 70000 means 70000.
       - Return null if no maximum budget is specified.

    3. min_ram_gb:
       - Extract the minimum RAM requirement in GB.
       - For example, at least 16GB RAM means 16.
       - Return null if not specified.

    4. min_storage_gb:
       - Extract the minimum storage requirement in GB.
       - For example, 512GB SSD means 512.
       - Return null if not specified.

    5. cpu_options:
       - Extract acceptable processor alternatives.
       - Intel Core i5 means brand Intel, family Core i5.
       - AMD Ryzen 5 means brand AMD, family Ryzen 5.
       - If the user says Intel i5 OR Ryzen 5, include both alternatives.
       - Return an empty array if no processor is specified.

    Important:
    - Never invent specifications.
    - Preserve OR alternatives.
    - Do not convert soft preferences into hard filters.
    - Return only information supported by the user's query.
    """

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_query
            }
        ],
        format=QUERY_SCHEMA,
        options={
            "temperature": 0
        }
    )

    result = json.loads(response.message.content)

    validate_result(result)

    return result


def validate_result(result):
    """Validate extracted metadata values."""

    filters = result["filters"]

    max_price = filters["max_price"]
    min_ram = filters["min_ram_gb"]
    min_storage = filters["min_storage_gb"]

    if max_price is not None and max_price <= 0:
        raise ValueError("Invalid maximum price.")

    if min_ram is not None and min_ram <= 0:
        raise ValueError("Invalid minimum RAM.")

    if min_storage is not None and min_storage <= 0:
        raise ValueError("Invalid minimum storage.")

    allowed_cpu_brands = {"Intel", "AMD"}

    for cpu in filters["cpu_options"]:
        if cpu["brand"] not in allowed_cpu_brands:
            raise ValueError(
                f"Unsupported CPU brand: {cpu['brand']}"
            )


def main():
    print("LAPTOP QUERY UNDERSTANDING")
    print("=" * 50)

    user_query = input("\nEnter your laptop requirement: ")

    try:
        parsed_query = parse_query(user_query)

        print("\nStructured Query Output:")
        print(
            json.dumps(
                parsed_query,
                indent=4
            )
        )

    except Exception as error:
        print(f"\nQuery parsing failed: {error}")


if __name__ == "__main__":
    main()
