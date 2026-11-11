
import json
import os
import re

import ollama
from pinecone import Pinecone, DenseVectorQuery
from sentence_transformers import SentenceTransformer



pc = Pinecone(api_key=os.environ["PINECONE_API_KEY"])
index = pc.index("genai-document-search")


model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")


with open("7eleven_products_simple.json", encoding="utf-8") as file:
    products = json.load(file)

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
        model="llama3.2:3b",
        messages=[{"role": "user", "content": prompt}],
        format="json",
        options={"temperature": 0},
    )

    return json.loads(response["message"]["content"])


def get_price(price_text):
    match = re.search(r"\d+(?:\.\d+)?", str(price_text))
    return float(match.group()) if match else None


while True:
    question = input("\nWhat product are you looking for? ").strip()

    if question.lower() in {"exit", "quit"}:
        print("Goodbye!")
        break

    if not question:
        continue

    try:

        details = understand_query(question)

        search_text = details.get("search_text") or question
        max_price = details.get("max_price")
        category = details.get("category")
        brand = details.get("brand")
        availability = details.get("availability", "in_stock")

        print("\nInterpreted search:", search_text)

        conditions = []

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

        pinecone_filter = None

        if len(conditions) == 1:
            pinecone_filter = conditions[0]
        elif conditions:
            pinecone_filter = {"$and": conditions}


        query_embedding = model.encode(search_text).tolist()

        search_args = {
            "namespace": "product-catalogue",
            "top_k": 100,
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

        if pinecone_filter:
            search_args["filter"] = pinecone_filter

        results = index.documents.search(**search_args)


        matches = []

        for product in results.matches:
            price = get_price(getattr(product, "price", ""))

            if max_price is not None:
                try:
                    if price is None or price >= float(max_price):
                        continue
                except (TypeError, ValueError):
                    continue

            matches.append(product)


        print("\nSearch results:")

        if not matches:
            print("No matching products found.")
            continue

        for product in matches[:5]:
            print("\n------------------------------")
            print("Product:", getattr(product, "title", ""))
            print("Description:", getattr(product, "description", ""))
            print("Brand:", getattr(product, "brand", ""))
            print("Price:", getattr(product, "price", ""))
            print("Availability:", getattr(product, "availability", ""))
            print("Category:", getattr(product, "category", ""))
            print("Store:", getattr(product, "store_code", ""))
            print("Similarity:", f"{product.score:.4f}")

    except Exception as error:
        print(f"Search failed: {error}")
        print("Check that Ollama and Pinecone are available.")
