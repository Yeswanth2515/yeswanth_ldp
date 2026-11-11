from pathlib import Path
from langchain.tools import tool
BASE_DIR = Path(__file__).parent
POLICY_FILE = BASE_DIR / "company_policy.txt"
@tool
def search_company_policy(query: str) -> str:
    """Search the company leave policy and return relevant information."""
    document = POLICY_FILE.read_text(encoding="utf-8")
    sentences = document.split(".")
    keywords = query.lower().split()
    results = []
    for sentence in sentences:
        sentence = sentence.strip()
        if not sentence:
            continue
        sentence_words = sentence.lower().split()
        if any(keyword in sentence_words for keyword in keywords):
            results.append(sentence)
    if results:
        return "\n".join(results)
    return "No relevant information found in the company policy."


# if __name__ == "__main__":
#     query = "paid leaves"
#     result = search_company_policy(query)
#     print("Search query:", query)
#     print("Retrieved information:")
#     print(result)