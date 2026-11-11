"""Callable hybrid product search used by the Flask chatbot."""
import json, os, re
import ollama
from pinecone import Pinecone, DenseVectorQuery
from sentence_transformers import SentenceTransformer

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
with open("7eleven_products_simple.json", encoding="utf-8") as f:
    products = json.load(f)
products_by_id = {str(p.get("id", "")): p for p in products}
categories = sorted({p["category"] for p in products if p.get("category")})
brands = sorted({p["brand"] for p in products if p.get("brand")})


def understand_query(question):
    prompt = f'''Convert the user's product search into JSON.
Available categories: {json.dumps(categories)}
Available brands: {json.dumps(brands)}
Return exactly these fields:
{{"search_text":"the product or concept to search for","category":null,"brand":null,"max_price":null,"availability":"in_stock"}}
Rules:
- Use an exact available category or brand, otherwise null.
- max_price must be a number only when the user specifies a maximum price.
- "under $4" means a price strictly below 4.
- availability can be "in_stock", "out_of_stock", or "any".
- Default availability is "in_stock".
- Do not invent a budget or other filter.
- Keep search_text focused on the product the user wants.
- Return valid JSON only.
User query: {question}'''
    response = ollama.chat(model=MODEL_NAME, messages=[{"role": "user", "content": prompt}], format="json", options={"temperature": 0})
    return json.loads(response["message"]["content"])


def get_price(price_text):
    match = re.search(r"\d+(?:\.\d+)?", str(price_text))
    return float(match.group()) if match else None


def build_pinecone_filter(details):
    conditions = []
    availability = details.get("availability", "in_stock")
    category, brand = details.get("category"), details.get("brand")
    if availability in {"in_stock", "out_of_stock"}:
        conditions.append({"availability": {"$eq": availability}})
    if category in categories:
        conditions.append({"category": {"$eq": category}})
    if brand in brands:
        conditions.append({"brand": {"$eq": brand}})
    if len(conditions) == 1:
        return conditions[0]
    if conditions:
        return {"$and": conditions}
    return None


def passes_filters(product, details):
    category, brand = details.get("category"), details.get("brand")
    availability = details.get("availability", "in_stock")
    if availability in {"in_stock", "out_of_stock"} and product.get("availability") != availability:
        return False
    if category in categories and product.get("category") != category:
        return False
    if brand in brands and product.get("brand") != brand:
        return False
    if details.get("max_price") is not None:
        price = get_price(product.get("price", ""))
        try:
            if price is None or price >= float(details["max_price"]):
                return False
        except (TypeError, ValueError):
            return False
    return True


def keyword_search(search_text, details):
    query_words = set(re.findall(r"\w+", search_text.lower()))
    if not query_words:
        return []
    ranked = []
    for p in products:
        if not passes_filters(p, details):
            continue
        text = " ".join(str(p.get(k, "")) for k in ("id", "title", "description", "brand", "category", "sub_category")).lower()
        matched = query_words & set(re.findall(r"\w+", text))
        if matched:
            ranked.append({"id": str(p.get("id", "")), "keyword_score": len(matched)})
    ranked.sort(key=lambda item: item["keyword_score"], reverse=True)
    return ranked[:TOP_K]


def vector_search(search_text, details):
    query_embedding = model.encode(search_text).tolist()
    args = {"namespace": NAMESPACE, "top_k": TOP_K,
            "score_by": [DenseVectorQuery(field="embedding", values=query_embedding)],
            "include_fields": ["title", "description", "brand", "price", "availability", "category", "store_code"]}
    pinecone_filter = build_pinecone_filter(details)
    if pinecone_filter:
        args["filter"] = pinecone_filter
    results = index.documents.search(**args)
    ranked = []
    for p in results.matches:
        product_id = str(getattr(p, "id", ""))
        if not product_id:
            continue
        if details.get("max_price") is not None:
            price = get_price(getattr(p, "price", ""))
            try:
                if price is None or price >= float(details["max_price"]):
                    continue
            except (TypeError, ValueError):
                continue
        ranked.append({"id": product_id, "vector_score": float(p.score)})
    return ranked


def reciprocal_rank_fusion(keyword_results, vector_results):
    scores = {}
    for ranking in (keyword_results, vector_results):
        for rank, result in enumerate(ranking, start=1):
            pid = result["id"]
            scores[pid] = scores.get(pid, 0) + 1 / (RRF_K + rank)
    ids = sorted(scores, key=lambda pid: scores[pid], reverse=True)
    return [{"id": pid, "rrf_score": scores[pid]} for pid in ids[:FINAL_RESULTS]]


def search_products(question):
    """Run the existing pipeline for one message and return JSON-safe data."""
    details = understand_query(question)
    search_text = details.get("search_text") or question
    keywords = keyword_search(search_text, details)
    vectors = vector_search(search_text, details)
    hybrid = reciprocal_rank_fusion(keywords, vectors)
    found = []
    for result in hybrid:
        p = products_by_id.get(result["id"])
        if not p:
            continue
        found.append({"id": result["id"], "title": p.get("title", ""),
                      "description": p.get("description", ""), "brand": p.get("brand", ""),
                      "price": p.get("price", ""), "availability": p.get("availability", ""),
                      "category": p.get("category", ""), "score": round(result["rrf_score"], 6)})
    reply = (f'I found {len(found)} product match(es) for: “{search_text}”.' if found else
             'I could not find matching products. Try a product name, category, brand, or budget such as “pizza under $4”.')
    return {"reply": reply, "search_text": search_text,
            "filters": {"category": details.get("category"), "brand": details.get("brand"),
                        "max_price": details.get("max_price"), "availability": details.get("availability", "in_stock")},
            "products": found}
