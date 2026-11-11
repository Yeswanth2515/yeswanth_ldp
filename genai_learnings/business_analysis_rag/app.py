"""Flask web interface for the Reliance Industries RAG business analyst."""
from __future__ import annotations

import threading
from flask import Flask, jsonify, render_template, request

from chatbot import RAGChatbot

app = Flask(__name__)
app.config["JSON_SORT_KEYS"] = False

_chatbot = None
_chatbot_lock = threading.Lock()


def get_chatbot() -> RAGChatbot:
    global _chatbot
    if _chatbot is None:
        with _chatbot_lock:
            if _chatbot is None:
                _chatbot = RAGChatbot()
                _chatbot.initialize()
    return _chatbot


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/health")
def health():
    return jsonify({"status": "ok", "service": "Reliance Business Analysis Chatbot"})


@app.post("/chat")
def chat():
    payload = request.get_json(silent=True) or {}
    question = str(payload.get("message", "")).strip()
    if not question:
        return jsonify({"error": "Please enter a question."}), 400
    if len(question) > 4000:
        return jsonify({"error": "Please keep your question under 4,000 characters."}), 400

    try:
        result = get_chatbot().ask(question)
        return jsonify(result)
    except Exception as exc:  # return a useful message; full traceback remains in terminal
        app.logger.exception("Chat request failed")
        return jsonify({
            "error": (
                "The chatbot could not process this question. Check that Milvus is "
                "available and Ollama is running with llama3.2:3b pulled. "
                f"Technical detail: {exc}"
            )
        }), 500


if __name__ == "__main__":
    # Local development server; do not expose this debug server to the public internet.
    app.run(host="127.0.0.1", port=5000, debug=False)
