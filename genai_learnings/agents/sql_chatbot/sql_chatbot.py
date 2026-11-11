
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from database import db, get_database_schema

load_dotenv()

if not os.getenv("GOOGLE_API_KEY"):
    raise RuntimeError("GOOGLE_API_KEY is missing. Add it to your .env file.")

llm = ChatGoogleGenerativeAI(
    model=os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite"),
    temperature=0
)


def _history_as_text(chat_history):
    if not chat_history:
        return "No previous conversation."

    lines = []

    for item in chat_history[-10:]:
        lines.append(f"User: {item.get('question', '')}")
        lines.append(f"Assistant: {item.get('answer', '')}")

    return "\n".join(lines)


def generate_sql(question: str, chat_history: list) -> str:
    schema = get_database_schema()

    prompt = f"""
You are an expert MySQL query generator for a retail store database.

Database schema:
{schema}

Previous conversation:
{_history_as_text(chat_history)}

Current user question:
{question}

Instructions:
1. Generate a valid MySQL query.
2. Use only tables and columns provided in the schema.
3. Use appropriate JOIN conditions based on foreign keys.
4. Use previous conversation to understand follow-up questions.
5. Return only the SQL query, without Markdown fences or explanations.
"""

    response = llm.invoke(prompt)
    content = response.content

    if isinstance(content, str):
        return content.strip()

    if isinstance(content, list):
        return "\n".join(
            block.get("text", "")
            for block in content
            if isinstance(block, dict) and block.get("type") == "text"
        ).strip()

    return str(content)


def generate_answer(
    question: str,
    sql_query: str,
    query_result: str,
    chat_history: list
) -> str:

    prompt = f"""
You are a helpful assistant for a retail store database.

Previous conversation:
{_history_as_text(chat_history)}

Current user question:
{question}

SQL query executed:
{sql_query}

Database results:
{query_result}

Instructions:
1. Answer using the database results and relevant conversation context.
2. Do not invent facts or assume additional information.
3. Present numerical values clearly.
4. Use a simple, conversational tone.
5. If the results are empty, clearly mention that no matching records were found.
"""

    response = llm.invoke(prompt)
    content = response.content

    if isinstance(content, str):
        return content.strip()

    if isinstance(content, list):
        return "\n".join(
            block.get("text", "")
            for block in content
            if isinstance(block, dict) and block.get("type") == "text"
        ).strip()

    return str(content)


def answer_question(question: str, chat_history: list) -> dict:
    generated_sql = generate_sql(question, chat_history)

    query_result = db.run(generated_sql)

    answer = generate_answer(
        question,
        generated_sql,
        query_result,
        chat_history
    )

    return {
        "answer": answer,
        "sql": generated_sql,
        "result": query_result,
    }
