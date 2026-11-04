
import json
import re
import requests
from bs4 import BeautifulSoup
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

# Separate LLM configurations
json_llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0,
    format="json"
)

chat_llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


# Extract article content
def extract_article(url):
    response = requests.get(
        url,
        headers={"User-Agent": "Mozilla/5.0"},
        timeout=20
    )
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    title = soup.title.get_text(strip=True) if soup.title else url

    article = soup.find("article") or soup.find("main") or soup.body

    if not article:
        raise ValueError("Article content not found.")

    content = " ".join(
        p.get_text(" ", strip=True) for p in article.find_all("p")
    )

    if len(content) < 200:
        raise ValueError("Not enough article content extracted.")

    return title, content[:12000]


# Generate summary and category
def summarize_article(title, content):
    prompt = ChatPromptTemplate.from_template("""
    Summarize this news article in 2-4 sentences.
    Identify its publication date and category.
    Use only the article. Do not invent information.

    Return JSON with these keys:
    {{
        "date": "publication date or Unknown",
        "summary": "article summary",
        "articleType": "technology/business/sports/etc."
    }}

    Title: {title}
    Article: {content}
    """)

    response = (prompt | json_llm).invoke({
        "title": title,
        "content": content
    })

    data = json.loads(response.content)

    return {
        "date": str(data.get("date", "Unknown")),
        "summary": str(data["summary"]),
        "articleType": str(data["articleType"]).lower()
    }


# Process articles and save JSON
def process_news():
    with open("articles.json", encoding="utf-8") as file:
        urls = json.load(file)

    try:
        with open("data/news.json", encoding="utf-8") as file:
            news = json.load(file)
    except FileNotFoundError:
        news = []

    successful = 0

    for url in urls:
        if any(item.get("url") == url for item in news):
            print("\nAlready processed:", url)
            continue

        try:
            print("\nProcessing:", url)

            title, content = extract_article(url)
            result = summarize_article(title, content)

            result["title"] = title
            result["url"] = url
            news.append(result)
            successful += 1

            print("Summary:", result["summary"])

        except Exception as error:
            print("Failed:", error)

    if successful:
        with open("data/news.json", "w", encoding="utf-8") as file:
            json.dump(news, file, indent=4, ensure_ascii=False)

    print(f"\nSuccessfully processed: {successful}")
    print(f"Total saved articles: {len(news)}")


# Ask questions using saved JSON
def ask_questions():
    try:
        with open("data/news.json", encoding="utf-8") as file:
            news = json.load(file)
    except FileNotFoundError:
        print("No news data found. Summarize articles first.")
        return

    if not news:
        print("No summaries available. Choose option 1 first.")
        return

    prompt = ChatPromptTemplate.from_template("""
    You are a news assistant.

    Answer the user's question in clear, simple English.
    Use only the information in the supplied news data.
    Do not return JSON.
    Do not repeat the entire news data.
    If the answer is unavailable, clearly say:
    "This information is not available in the summarized articles."

    News data:
    {news}

    User question:
    {question}

    Answer:
    """)

    chain = prompt | chat_llm

    while True:
        question = input("\nAsk a question (type exit to stop): ")

        if question.lower() == "exit":
            break

        answer = chain.invoke({
            "news": json.dumps(news, ensure_ascii=False),
            "question": question
        })

        print("\nAnswer:", answer.content)


# Main menu
while True:
    print("\n1. Summarize News Articles")
    print("2. Ask Questions")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        process_news()
    elif choice == "2":
        ask_questions()
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")
