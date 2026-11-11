
import json
import re



with open("7eleven_products_simple.json", encoding="utf-8") as file:
    products = json.load(file)


def keyword_search(query):
    query_words = set(re.findall(r"\w+", query.lower()))

    results = []

    for product in products:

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
            results.append((product, len(matched_words)))


    results.sort(key=lambda item: item[1], reverse=True)

    return results[:5]


while True:
    query = input("\nEnter a product search (or 'exit'): ").strip()

    if query.lower() in {"exit", "quit"}:
        print("Goodbye!")
        break

    if not query:
        continue

    results = keyword_search(query)

    print("\nKeyword search results:")

    if not results:
        print("No keyword matches found.")
        continue

    for product, score in results:
        print("\n------------------------------")
        print("Product:", product.get("title", ""))
        print("Description:", product.get("description", ""))
        print("Price:", product.get("price", ""))
        print("Category:", product.get("category", ""))
        print("Matched words:", score)
