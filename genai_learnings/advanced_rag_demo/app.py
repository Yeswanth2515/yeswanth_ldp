
import atexit
import re
from pathlib import Path

from flask import Flask, jsonify, render_template, request
from pymilvus import MilvusClient
from sentence_transformers import SentenceTransformer

from query_construction.self_query import transform_query

from query_construction.self_query_search import (
    COLLECTION_NAME,
    OUTPUT_FIELDS,
    build_filter_expression,
    extract_search_results,
    resolve_semantic_query,
    search_laptops,
)

from reranking.pinecone_reranker_demo import (
    load_pinecone,
    rerank_documents,
)


# --------------------------------------------------
# Configuration
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

DATABASE_PATH = str(BASE_DIR / "data" / "laptops_milvus.db")

EMBEDDING_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

DEFAULT_MAX_LAPTOPS = 5
DEFAULT_RETRIEVAL_COUNT = 20

MAX_ALLOWED_LAPTOPS = 50
MAX_ALLOWED_RETRIEVAL_COUNT = 100


# --------------------------------------------------
# Flask application
# --------------------------------------------------

app = Flask(
    __name__,
    template_folder="frontend/templates",
    static_folder="frontend/static",
)


# --------------------------------------------------
# Initialize models and database connections once
# --------------------------------------------------

print("\nInitializing Laptop Discovery Assistant...")

print("\nLoading embedding model...")
embedding_model = SentenceTransformer(EMBEDDING_MODEL_NAME)

print("\nConnecting to Milvus Lite...")
milvus_client = MilvusClient(uri=DATABASE_PATH)

milvus_client.load_collection(
    collection_name=COLLECTION_NAME
)

print("\nConnecting to Pinecone...")
pinecone_client = load_pinecone()

print("\nLaptop Discovery Assistant is ready!")


# Close Milvus connection when the application exits
atexit.register(milvus_client.close)


# --------------------------------------------------
# Helper functions
# --------------------------------------------------

def to_json_value(value):
    """Convert NumPy-like values into JSON-compatible Python values."""

    if hasattr(value, "item"):
        return value.item()

    if isinstance(value, dict):
        return {
            key: to_json_value(item)
            for key, item in value.items()
        }

    if isinstance(value, list):
        return [to_json_value(item) for item in value]

    return value


def extract_model_name(page_content):
    """Extract the laptop model from its document content."""

    if not page_content:
        return "Laptop"

    match = re.search(
        r"Model:\s*(.*?)(?:\n|$)",
        page_content,
        re.IGNORECASE,
    )

    if match:
        return match.group(1).strip()

    return "Laptop"


def retrieve_and_rerank(query, max_laptops, retrieval_count):
    """
    Extract requirements, retrieve candidates from Milvus,
    and rerank them using Pinecone.
    """

    # 1. Transform the original query using Ollama

    transformed_query = transform_query(query)

    semantic_query = resolve_semantic_query(
        transformed_query.get("semantic_query"),
        query,
    )

    filters = transformed_query.get("filters", {})

    # 2. Build Milvus metadata filters

    filter_expression = build_filter_expression(filters)

    print("\nOriginal query:")
    print(query)

    print("\nSemantic query:")
    print(semantic_query)

    print("\nExtracted filters:")
    print(filters)

    print("\nMilvus filter expression:")
    print(filter_expression or "No metadata filters specified.")

    # 3. Retrieve candidates from Milvus

    print(f"\nRetrieving {retrieval_count} candidates from Milvus...")

    milvus_results = search_laptops(
        client=milvus_client,
        embedding_model=embedding_model,
        semantic_query=semantic_query,
        filter_expression=filter_expression,
        top_k=retrieval_count,
    )

    candidates = extract_search_results(milvus_results)

    if not candidates:
        return []

    print(f"Retrieved {len(candidates)} candidates.")

    # 4. Prepare documents for Pinecone

    documents = [
        laptop.get("page_content", "")
        for laptop in candidates
    ]

    # 5. Rerank candidates using the original user query

    print("\nReranking candidates using Pinecone...")

    reranked_results = rerank_documents(
        client=pinecone_client,
        query=query,
        documents=documents,
        top_n=min(max_laptops, len(documents)),
    )

    # 6. Map reranked results back to complete Milvus records

    recommended_laptops = []

    for result in reranked_results:

        original_index = result.index

        if not 0 <= original_index < len(candidates):
            continue

        candidate = candidates[original_index]

        details = {
            field: candidate.get(field)
            for field in OUTPUT_FIELDS
        }

        details["model"] = extract_model_name(
            details.get("page_content", "")
        )

        laptop = {
            "id": str(candidate.get("id", "")),
            "details": to_json_value(details),
            "reranker_score": float(result.score),
            "milvus_distance": float(
                candidate.get("similarity_score", 0.0)
            ),
        }

        recommended_laptops.append(laptop)

    return recommended_laptops


# --------------------------------------------------
# Home page
# --------------------------------------------------

@app.get("/")
def home():
    return render_template(
        "index.html",
        default_max_laptops=DEFAULT_MAX_LAPTOPS,
        default_retrieval_count=DEFAULT_RETRIEVAL_COUNT,
    )


# --------------------------------------------------
# Laptop search API
# --------------------------------------------------

@app.post("/api/search")
def search():

    payload = request.get_json(silent=True) or {}

    query = str(payload.get("query", "")).strip()

    if not query:
        return jsonify({
            "error": "Please enter a laptop requirement."
        }), 400

    try:
        max_laptops = int(
            payload.get("max_laptop", DEFAULT_MAX_LAPTOPS)
        )

        retrieval_count = int(
            payload.get(
                "top_k_retrieval",
                DEFAULT_RETRIEVAL_COUNT,
            )
        )

    except (TypeError, ValueError):
        return jsonify({
            "error": "Retrieval counts must be whole numbers."
        }), 400

    if not 1 <= max_laptops <= MAX_ALLOWED_LAPTOPS:
        return jsonify({
            "error": (
                f"Number of laptops must be between "
                f"1 and {MAX_ALLOWED_LAPTOPS}."
            )
        }), 400

    if not 1 <= retrieval_count <= MAX_ALLOWED_RETRIEVAL_COUNT:
        return jsonify({
            "error": (
                f"Retrieval count must be between "
                f"1 and {MAX_ALLOWED_RETRIEVAL_COUNT}."
            )
        }), 400

    try:
        laptops = retrieve_and_rerank(
            query=query,
            max_laptops=max_laptops,
            retrieval_count=retrieval_count,
        )

        return jsonify({
            "query": query,
            "count": len(laptops),
            "laptops": laptops,
        })

    except Exception as error:

        app.logger.exception("Laptop search failed")

        return jsonify({
            "error": f"Laptop search failed: {error}"
        }), 500


# --------------------------------------------------
# Start Flask application
# --------------------------------------------------

if __name__ == "__main__":
    app.run(
        debug=True,
        use_reloader=False,
    )
