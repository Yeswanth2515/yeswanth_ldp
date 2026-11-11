
import os
import re

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from database import db, get_database_schema

load_dotenv()

if not os.getenv("GOOGLE_API_KEY"):
    raise RuntimeError(
        "GOOGLE_API_KEY is missing. Add it to your .env file."
    )

llm = ChatGoogleGenerativeAI(
    model=os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite"),
    temperature=0
)


class SQLValidationError(ValueError):
    """Raised when generated SQL is not considered safe to execute."""


def _history_as_text(chat_history):
    if not chat_history:
        return "No previous conversation."

    lines = []

    for item in chat_history[-10:]:
        lines.append(f"User: {item.get('question', '')}")
        lines.append(f"Assistant: {item.get('answer', '')}")

    return "\n".join(lines)


def validate_sql(sql_query: str) -> str:
    """
    Apply conservative checks to generated SQL.

    Only single-statement SELECT queries are allowed.
    """

    if not sql_query or not sql_query.strip():
        raise SQLValidationError("Gemini generated an empty SQL query.")

    query = sql_query.strip()

    # Remove Markdown SQL code fences, if Gemini adds them.
    query = re.sub(
        r"^```(?:sql)?\s*|\s*```$",
        "",
        query,
        flags=re.IGNORECASE
    ).strip()

    # Reject SQL comments to prevent hiding additional statements.
    if re.search(r"--|/\*|\*/|#", query):
        raise SQLValidationError(
            "SQL comments are not allowed."
        )

    # Permit one optional semicolon at the end only.
    query = query.rstrip()

    if query.endswith(";"):
        query = query[:-1].rstrip()

    if ";" in query:
        raise SQLValidationError(
            "Multiple SQL statements are not allowed."
        )

    # Only SELECT and WITH queries are accepted.
    if not re.match(r"^(SELECT|WITH)\b", query, re.IGNORECASE):
        raise SQLValidationError(
            "Only SELECT queries are allowed."
        )

    # Reject database modification and administrative operations.
    forbidden_keywords = [
        "INSERT",
        "UPDATE",
        "DELETE",
        "DROP",
        "ALTER",
        "CREATE",
        "TRUNCATE",
        "REPLACE",
        "RENAME",
        "GRANT",
        "REVOKE",
        "CALL",
        "EXECUTE",
        "LOAD",
        "HANDLER",
        "INTO",
    ]

    for keyword in forbidden_keywords:
        pattern = rf"\b{keyword}\b"

        if re.search(pattern, query, re.IGNORECASE):
            raise SQLValidationError(
                f"SQL contains a prohibited operation: {keyword}"
            )

    # Reject locking queries.
    if re.search(
        r"\bFOR\s+(UPDATE|SHARE)\b|\bLOCK\s+IN\s+SHARE\s+MODE\b",
        query,
        re.IGNORECASE
    ):
        raise SQLValidationError(
            "Locking queries are not allowed."
        )

    # Reject potentially disruptive or side-effecting functions.
    forbidden_functions = [
        "SLEEP",
        "BENCHMARK",
        "LOAD_FILE",
        "GET_LOCK",
        "RELEASE_LOCK",
        "IS_FREE_LOCK",
        "IS_USED_LOCK",
    ]

    for function in forbidden_functions:
        pattern = rf"\b{function}\s*\("

        if re.search(pattern, query, re.IGNORECASE):
            raise SQLValidationError(
                f"SQL contains a prohibited function: {function}"
            )

    return query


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
1. Generate one valid MySQL SELECT query only.
2. Never generate INSERT, UPDATE, DELETE, DROP, ALTER,
   CREATE, TRUNCATE, or other modification statements.
3. Use only tables and columns provided in the schema.
4. Use appropriate JOIN conditions based on foreign keys.
5. Use previous conversation to understand follow-up questions.
6. Return only the SQL query, without Markdown fences or explanations.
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

    # Validate the generated SQL before executing it.
    safe_sql = validate_sql(generated_sql)

    # Execute only the validated query.
    query_result = db.run(safe_sql)

    answer = generate_answer(
        question,
        safe_sql,
        query_result,
        chat_history
    )

    return {
        "answer": answer,
        "sql": safe_sql,
        "result": query_result,
    }
