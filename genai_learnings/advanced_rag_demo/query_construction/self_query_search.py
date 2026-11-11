
import json
from sentence_transformers import SentenceTransformer
from pymilvus import MilvusClient

from query_construction.self_query import transform_query


# Model configuration
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# Milvus configuration
DATABASE_PATH = "data/laptops_milvus.db"
COLLECTION_NAME = "laptop_products"

TOP_K = 20


OUTPUT_FIELDS = [
    "page_content",
    "brand",
    "device_category",
    "price",
    "rating",
    "cpu_brand",
    "cpu_family",
    "cpu_series",
    "cpu_model",
    "cpu_core_count",
    "cpu_thread_count",
    "ram_gb",
    "storage_gb",
    "display_width_px",
    "display_height_px",
    "display_size_inch",
    "gpu_brand",
    "gpu_series",
    "gpu_model",
    "gpu_vram_gb",
    "gpu_type",
    "os_name",
    "warranty_years"
]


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


def resolve_semantic_query(semantic_query, user_query):
    """Use the original query if Ollama returns a placeholder."""

    if not isinstance(semantic_query, str):
        return user_query

    semantic_query = semantic_query.strip()

    invalid_values = {
        "",
        "a short description for semantic search",
        "semantic query",
        "search query"
    }

    if semantic_query.lower() in invalid_values:
        print(
            "\nWarning: Ollama returned a placeholder semantic query."
        )
        print("Using the original user query for semantic search.")

        return user_query

    return semantic_query


def escape_string(value):
    """Escape strings used in Milvus filter expressions."""
    return value.replace("\\", "\\\\").replace('"', '\\"')


def build_filter_expression(filters):
    """Validate structured filters and build a Milvus expression."""

    if not isinstance(filters, dict):
        raise ValueError("Filters must be a JSON object.")

    conditions = []

    allowed_fields = NUMERIC_FIELDS | STRING_FIELDS

    unsupported_fields = set(filters.keys()) - allowed_fields

    if unsupported_fields:
        raise ValueError(
            f"Unsupported filter fields: {', '.join(sorted(unsupported_fields))}"
        )

    # String filters
    for field in STRING_FIELDS:
        value = filters.get(field)

        if value is None:
            continue

        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{field} must be a non-empty string.")

        value = escape_string(value.strip())

        conditions.append(f'{field} == "{value}"')

    # Numeric filters
    for field in NUMERIC_FIELDS:
        condition = filters.get(field)

        if condition is None:
            continue

        if not isinstance(condition, dict):
            raise ValueError(f"{field} must be a filter object.")

        operator = condition.get("operator")
        value = condition.get("value")

        if operator not in {"<=", ">=", "=="}:
            raise ValueError(f"Invalid operator for {field}.")

        if value is None:
            raise ValueError(f"Missing value for {field}.")

        try:
            numeric_value = float(value)
        except (TypeError, ValueError):
            raise ValueError(f"Invalid numeric value for {field}.")

        if numeric_value < 0:
            raise ValueError(f"{field} cannot be negative.")

        conditions.append(
            f"{field} {operator} {numeric_value:g}"
        )

    return " and ".join(conditions)


def search_laptops(
    client,
    embedding_model,
    semantic_query,
    filter_expression="",
    top_k=TOP_K
):
    """Perform metadata-filtered semantic search in Milvus."""

    query_embedding = embedding_model.encode(
        semantic_query,
        normalize_embeddings=True
    )

    search_arguments = {
        "collection_name": COLLECTION_NAME,
        "data": [query_embedding.tolist()],
        "limit": top_k,
        "output_fields": OUTPUT_FIELDS
    }

    if filter_expression:
        search_arguments["filter"] = filter_expression

    return client.search(**search_arguments)


def extract_search_results(results):
    """Convert Milvus search results into simple Python dictionaries."""

    laptops = []

    if not results or not results[0]:
        return laptops

    for result in results[0]:
        entity = result["entity"]

        laptop = {
            "id": result["id"],
            "similarity_score": float(result["distance"]),
            **entity
        }

        laptops.append(laptop)

    return laptops


def main():
    print("SELF-QUERYING RETRIEVAL")
    print("=" * 60)

    user_query = input("\nEnter your laptop requirement: ")

    print("\n1. Transforming query using Ollama...")

    transformed_query = transform_query(user_query)

    semantic_query = resolve_semantic_query(
        transformed_query.get("semantic_query"),
        user_query
    )

    filters = transformed_query["filters"]

    print("\nSemantic query:")
    print(semantic_query)

    print("\nExtracted filters:")
    print(json.dumps(filters, indent=4))

    print("\n2. Building Milvus filters...")

    filter_expression = build_filter_expression(filters)

    print(
        filter_expression
        if filter_expression
        else "No metadata filters specified."
    )

    print("\n3. Loading embedding model...")

    embedding_model = SentenceTransformer(EMBEDDING_MODEL)

    print("\n4. Connecting to Milvus...")

    client = MilvusClient(uri=DATABASE_PATH)

    try:
        client.load_collection(
            collection_name=COLLECTION_NAME
        )

        print("\n5. Performing filtered semantic search...")

        results = search_laptops(
            client,
            embedding_model,
            semantic_query,
            filter_expression,
            TOP_K
        )

        laptops = extract_search_results(results)

        print("\nSEARCH RESULTS")
        print("=" * 60)

        if not laptops:
            print("No laptops matched your requirements.")
            return

        for index, laptop in enumerate(laptops, start=1):
            print(f"\nResult {index}")
            print(f"Brand: {laptop.get('brand')}")
            print(f"Price: Rs. {laptop.get('price')}")
            print(f"RAM: {laptop.get('ram_gb')} GB")
            print(f"Storage: {laptop.get('storage_gb')} GB")
            print(
                f"Processor: {laptop.get('cpu_brand')} "
                f"{laptop.get('cpu_family')} "
                f"{laptop.get('cpu_series')} "
                f"{laptop.get('cpu_model')}"
            )
            print(f"GPU: {laptop.get('gpu_brand')}")
            print(f"Details: {laptop.get('page_content')}")
            print(f"Similarity: {laptop.get('similarity_score'):.4f}")
            print("-" * 60)

    finally:
        client.close()


if __name__ == "__main__":
    main()
