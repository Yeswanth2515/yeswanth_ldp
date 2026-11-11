from langchain_google_genai import ChatGoogleGenerativeAI


MODEL_NAME = "gemini-3.5-flash-lite"


def get_llm():
    return ChatGoogleGenerativeAI(
        model=MODEL_NAME,
        temperature=0,
    )


def extract_content(message):
    """Return model message content as a plain string.

    Gemini can return structured content blocks instead of a plain string.
    The agent workflows need strings when passing one agent's output to the
    next agent and when classifying handoff requests.
    """
    content = getattr(message, "content", message)

    if isinstance(content, str):
        return content

    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                text = block.get("text")
                if text is not None:
                    parts.append(str(text))
            else:
                text = getattr(block, "text", None)
                if text is not None:
                    parts.append(str(text))
        return "\n".join(parts).strip()

    return str(content)
