
import json
import re
import ollama


MODEL_NAME = "llama3.2:3b"

VALID_CATEGORIES = {
    "General",
    "Gaming",
    "Thin & Light",
    "Business",
    "Convertible"
}

NUMERIC_FIELDS = {
    "price",
    "ram_gb",
    "storage_gb"
}

STRING_FIELDS = {
    "brand",
    "device_category",
    "cpu_brand",
    "cpu_family",
    "cpu_series",
    "gpu_brand"
}

OPERATOR_MAP = {
    "<=": "<=",
    "under": "<=",
    "below": "<=",
    "less than": "<=",
    "maximum": "<=",
    "max": "<=",
    "up to": "<=",

    ">=": ">=",
    "above": ">=",
    "over": ">=",
    "at least": ">=",
    "minimum": ">=",
    "min": ">=",

    "==": "==",
    "exactly": "=="
}


SYSTEM_PROMPT = """
You are a query transformation assistant for an Indian laptop
discovery application.

Convert the user's natural-language laptop requirements into JSON.

Return exactly this structure:

{
    "semantic_query": "A short description for semantic search",
    "filters": {
        "brand": null,
        "device_category": null,
        "price": {
            "operator": null,
            "value": null
        },
        "ram_gb": {
            "operator": null,
            "value": null
        },
        "storage_gb": {
            "operator": null,
            "value": null
        },
        "cpu_brand": null,
        "cpu_family": null,
        "cpu_series": null,
        "gpu_brand": null
    }
}

Rules:
1. Extract only conditions explicitly mentioned by the user.
2. Use null when a condition is not specified.
3. Use lowercase for brand names.
4. Valid device categories are:
   General, Gaming, Thin & Light, Business, Convertible.
5. Do not use Laptop as a device category.
6. Numeric operators must be <=, >=, or ==.
7. "Under", "below", "less than", "maximum", and "up to"
   mean <=.
8. "Above", "over", "at least", and "minimum" mean >=.
9. "Exactly" means ==.
10. IMPORTANT: Always extract SSD and storage capacity into
    storage_gb. For example, "512GB SSD" means storage_gb
    with value 512.
11. Convert TB to GB when extracting storage capacity.
    For example, 1TB SSD means 1024GB.
12. Extract CPU brand, family, and series separately when clear.
13. Do not invent specifications.
14. Preserve the complete user intent in semantic_query.
15. Return valid JSON only.
"""


def normalize_operator(operator):
    """Convert natural-language operators into comparison operators."""

    if not isinstance(operator, str):
        return None

    return OPERATOR_MAP.get(operator.strip().lower())


def extract_storage_filter(user_query):
    """
    Extract storage capacity directly from the original query.

    This acts as a fallback when the LLM misses SSD/storage details.
    """

    query = user_query.lower()

    operator_pattern = (
        r"(at least|minimum|more than|greater than|"
        r"above|over|under|below|less than|maximum|"
        r"max|up to|exactly)"
    )

    patterns = [
        rf"(?:ssd|storage)\s*(?:of\s*)?{operator_pattern}?\s*"
        rf"(\d+(?:\.\d+)?)\s*(tb|gb)",

        rf"{operator_pattern}?\s*(\d+(?:\.\d+)?)\s*(tb|gb)"
        rf"\s*(?:ssd|storage)"
    ]

    for pattern in patterns:
        match = re.search(pattern, query)

        if not match:
            continue

        groups = match.groups()

        if len(groups) == 3:
            operator_text, amount, unit = groups
        else:
            continue

        amount = float(amount)

        if unit == "tb":
            amount *= 1024

        operator = normalize_operator(operator_text) if operator_text else "=="

        if operator is None:
            operator = "=="

        return {
            "operator": operator,
            "value": amount
        }

    return None


def validate_transformed_query(result, user_query):
    """Validate and normalize the structured query."""

    if not isinstance(result, dict):
        raise ValueError("Invalid query returned by Ollama.")

    semantic_query = result.get("semantic_query")
    filters = result.get("filters")

    if not isinstance(semantic_query, str) or not semantic_query.strip():
        raise ValueError("Invalid semantic query.")

    if not isinstance(filters, dict):
        raise ValueError("Filters must be a JSON object.")

    allowed_fields = NUMERIC_FIELDS | STRING_FIELDS

    unsupported_fields = set(filters) - allowed_fields

    if unsupported_fields:
        raise ValueError(
            "Unsupported filter fields: "
            + ", ".join(sorted(unsupported_fields))
        )

    normalized_filters = {}

    for field in STRING_FIELDS:
        value = filters.get(field)

        if value is None:
            normalized_filters[field] = None
            continue

        if not isinstance(value, str) or not value.strip():
            normalized_filters[field] = None
            continue

        value = value.strip()

        if field == "brand":
            value = value.lower()

        if field == "device_category" and value not in VALID_CATEGORIES:
            value = None

        normalized_filters[field] = value

    for field in NUMERIC_FIELDS:
        condition = filters.get(field)

        if condition is None or not isinstance(condition, dict):
            normalized_filters[field] = None
            continue

        operator = normalize_operator(condition.get("operator"))
        value = condition.get("value")

        if operator is None or value is None:
            normalized_filters[field] = None
            continue

        try:
            numeric_value = float(value)

            if numeric_value < 0:
                raise ValueError

        except (TypeError, ValueError):
            normalized_filters[field] = None
            continue

        normalized_filters[field] = {
            "operator": operator,
            "value": numeric_value
        }

    # Fallback: recover storage capacity if Ollama missed it.
    extracted_storage = extract_storage_filter(user_query)

    if extracted_storage is not None:
        normalized_filters["storage_gb"] = extracted_storage

    return {
        "semantic_query": semantic_query.strip(),
        "filters": normalized_filters
    }


def transform_query(user_query):
    """Convert natural-language requirements into structured JSON."""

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
        ]
    )

    result = json.loads(response["message"]["content"])

    return validate_transformed_query(result, user_query)


def main():
    print("SELF-QUERYING RETRIEVAL")
    print("=" * 50)

    user_query = input("\nEnter your laptop requirement: ")

    print("\nTransforming your query...")

    transformed_query = transform_query(user_query)

    print("\nStructured Query:")
    print(json.dumps(transformed_query, indent=4))


if __name__ == "__main__":
    main()
