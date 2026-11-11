
import json
import os
import re

import ollama
from pinecone import Pinecone, DenseVectorQuery
from sentence_transformers import SentenceTransformer


# Configuration
INDEX_NAME = "genai-document-search"
NAMESPACE = "product-catalogue"
MODEL_NAME = "llama3.2:3b"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

TOP_K = 10
FINAL_RESULTS = 5
RRF_K = 60



pc = Pinecone(api_key=os.environ["PINECONE_API_KEY"])
index = pc.index(INDEX_NAME)
model = SentenceTransformer(EMBEDDING_MODEL)


# Load the catalogue
with open("7eleven_products_simple.json", encoding="utf-8") as file:
    products = json.load(file)

products_by_id = {
    str(product.get("id", "")): product
    for product in products
}

categories = sorted({
    product["category"]
    for product in products
    if product.get("category")
})

brands = sorted({
    product["brand"]
    for product in products
    if product.get("brand")
})


def understand_query(question):
    prompt = f"""
Convert the user's product search into JSON.

Available categories: {json.dumps(categories)}
Available brands: {json.dumps(brands)}

Return exactly these fields:
{{
  "search_text": "the product or concept to search for",
  "category": null,
  "brand": null,
  "max_price": null,
  "availability": "in_stock"
}}

Rules:
- Use an exact available category or brand, otherwise null.
- max_price must be a number only when the user specifies a maximum price.
- "under $4" means a price strictly below 4.
- availability can be "in_stock", "out_of_stock", or "any".
- Default availability is "in_stock".
- Do not invent a budget or other filter.
- Keep search_text focused on the product the user wants.
- Return valid JSON only.

User query: {question}
"""

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}],
        format="json",
        options={"temperature": 0},
    )

    return json.loads(response["message"]["content"])


def get_price(price_text):
    match = re.search(r"\d+(?:\.\d+)?", str(price_text))
    return float(match.group()) if match else None


def build_pinecone_filter(details):
    conditions = []

    availability = details.get("availability", "in_stock")
    category = details.get("category")
    brand = details.get("brand")

    if availability in {"in_stock", "out_of_stock"}:
        conditions.append({
            "availability": {"$eq": availability}
        })

    if category in categories:
        conditions.append({
            "category": {"$eq": category}
        })

    if brand in brands:
        conditions.append({
            "brand": {"$eq": brand}
        })

    if len(conditions) == 1:
        return conditions[0]

    if conditions:
        return {"$and": conditions}

    return None


def passes_filters(product, details):
    """Apply the same filters to local keyword results."""
    category = details.get("category")
    brand = details.get("brand")
    availability = details.get("availability", "in_stock")
    max_price = details.get("max_price")

    if availability in {"in_stock", "out_of_stock"}:
        if product.get("availability") != availability:
            return False

    if category in categories and product.get("category") != category:
        return False

    if brand in brands and product.get("brand") != brand:
        return False

    if max_price is not None:
        price = get_price(product.get("price", ""))

        try:
            if price is None or price >= float(max_price):
                return False
        except (TypeError, ValueError):
            return False

    return True


def keyword_search(search_text, details):
    """Rank products by the number of query words they contain."""
    query_words = set(re.findall(r"\w+", search_text.lower()))

    if not query_words:
        return []

    ranked = []

    for product in products:
        if not passes_filters(product, details):
            continue

        searchable_text = " ".join([
            str(product.get("id", "")),
            str(product.get("title", "")),
            str(product.get("description", "")),
            str(product.get("brand", "")),
            str(product.get("category", "")),
            str(product.get("sub_category", "")),
        ]).lower()

        product_words = set(re.findall(r"\w+", searchable_text))
        matched_words = query_words & product_words

        if matched_words:
            ranked.append({
                "id": str(product.get("id", "")),
                "keyword_score": len(matched_words),
            })


    ranked.sort(key=lambda item: item["keyword_score"], reverse=True)

    return ranked[:TOP_K]


def vector_search(search_text, details):
    """Retrieve semantically similar products from Pinecone."""
    query_embedding = model.encode(search_text).tolist()

    search_args = {
        "namespace": NAMESPACE,
        "top_k": TOP_K,
        "score_by": [
            DenseVectorQuery(
                field="embedding",
                values=query_embedding,
            )
        ],
        "include_fields": [
            "title",
            "description",
            "brand",
            "price",
            "availability",
            "category",
            "store_code",
        ],
    }

    pinecone_filter = build_pinecone_filter(details)

    if pinecone_filter:
        search_args["filter"] = pinecone_filter

    results = index.documents.search(**search_args)

    ranked = []

    for product in results.matches:
        product_id = str(getattr(product, "id", ""))

        if not product_id:
            continue

        # Apply the maximum-price filter locally, as in the existing script
        price = get_price(getattr(product, "price", ""))

        if details.get("max_price") is not None:
            try:
                if price is None or price >= float(details["max_price"]):
                    continue
            except (TypeError, ValueError):
                continue

        ranked.append({
            "id": product_id,
            "vector_score": float(product.score),
        })

    return ranked


def reciprocal_rank_fusion(keyword_results, vector_results):
    """Combine ranked lists using Reciprocal Rank Fusion."""
    fused_scores = {}

    for ranking in (keyword_results, vector_results):
        for rank, result in enumerate(ranking, start=1):
            product_id = result["id"]

            contribution = 1 / (RRF_K + rank)

            fused_scores[product_id] = (
                fused_scores.get(product_id, 0) + contribution
            )

    ranked_ids = sorted(
        fused_scores,
        key=lambda product_id: fused_scores[product_id],
        reverse=True,
    )

    return [
        {
            "id": product_id,
            "rrf_score": fused_scores[product_id],
        }
        for product_id in ranked_ids[:FINAL_RESULTS]
    ]


def display_results(title, ranked_results):
    print(f"\n{title}")

    if not ranked_results:
        print("No matching products found.")
        return

    for result in ranked_results:
        product_id = result["id"]
        product = products_by_id.get(product_id)

        if product is None:
            print(f"\nProduct ID {product_id} is not in the local catalogue.")
            continue

        print("\n------------------------------")
        print("Product ID:", product_id)
        print("Product:", product.get("title", ""))
        print("Description:", product.get("description", ""))
        print("Brand:", product.get("brand", ""))
        print("Price:", product.get("price", ""))
        print("Availability:", product.get("availability", ""))
        print("Category:", product.get("category", ""))

        if "keyword_score" in result:
            print("Matched words:", result["keyword_score"])

        if "vector_score" in result:
            print("Vector similarity:", f"{result['vector_score']:.4f}")

        if "rrf_score" in result:
            print("Hybrid RRF score:", f"{result['rrf_score']:.6f}")


while True:
    question = input("\nWhat product are you looking for? ").strip()

    if question.lower() in {"exit", "quit"}:
        print("Goodbye!")
        break

    if not question:
        continue

    try:
        # 1. Interpret the natural-language query
        details = understand_query(question)
        search_text = details.get("search_text") or question

        print("\nInterpreted search:", search_text)
        print("Extracted filters:", {
            "category": details.get("category"),
            "brand": details.get("brand"),
            "max_price": details.get("max_price"),
            "availability": details.get("availability", "in_stock"),
        })

        # 2. Run keyword and vector retrieval independently
        keyword_results = keyword_search(search_text, details)
        vector_results = vector_search(search_text, details)

        # 3. Combine their rankings
        hybrid_results = reciprocal_rank_fusion(
            keyword_results,
            vector_results,
        )

        # 4. Display the results
        # display_results("KEYWORD SEARCH", keyword_results[:FINAL_RESULTS])
        # display_results("VECTOR SEARCH", vector_results[:FINAL_RESULTS])
        display_results("HYBRID SEARCH (RRF)", hybrid_results)

    except Exception as error:
        print(f"Search failed: {error}")
        print("Check that Ollama and Pinecone are available.")
