
import json
import os
from pathlib import Path

from pinecone import Pinecone
from sentence_transformers import SentenceTransformer


with Path("7eleven_products_simple.json").open(
    "r", encoding="utf-8"
) as file:
    products = json.load(file)


def prepare_product_text(product):
    return (
        f"Product: {product['title']}\n"
        f"Description: {product['description']}\n"
        f"Brand: {product.get('brand', '')}\n"
        f"Category: {product.get('category', '')}\n"
        f"Sub-category: {product.get('sub_category', '')}"
    )

product_texts = [prepare_product_text(p) for p in products]


model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
embeddings = model.encode(product_texts)


pc = Pinecone(api_key=os.environ["PINECONE_API_KEY"])
index = pc.index("genai-document-search")


records = []

for product, text, embedding in zip(products, product_texts, embeddings):
    records.append({
        "_id": product["id"],
        "embedding": embedding.tolist(),
        "text": text,
        "title": product["title"],
        "description": product["description"],
        "brand": product.get("brand", ""),
        "price": product.get("price", ""),
        "availability": product.get("availability", ""),
        "category": product.get("category", ""),
        "sub_category": product.get("sub_category", ""),
        "store_code": product.get("store_code", ""),
    })


response = index.documents.upsert(
    namespace="product-catalogue",
    documents=records,
)

print("Products prepared:", len(products))
print("Records submitted:", response.upserted_count)
print("Namespace: product-catalogue")
print("Upload request completed.")
