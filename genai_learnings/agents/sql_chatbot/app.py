
import os

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request, session

from sql_chatbot import answer_question

load_dotenv()

# Require a secure secret key instead of using a hardcoded fallback.
flask_secret_key = os.getenv("FLASK_SECRET_KEY")

if not flask_secret_key:
    raise RuntimeError(
        "FLASK_SECRET_KEY is missing. Add a secure key to your .env file."
    )

app = Flask(__name__)

app.config.update(
    SECRET_KEY=flask_secret_key,
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=os.getenv(
        "COOKIE_SECURE", "false"
    ).lower() in ("true", "1", "yes"),
)


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/api/chat")
def chat():
    payload = request.get_json(silent=True) or {}
    question = (payload.get("message") or "").strip()

    if not question:
        return jsonify({
            "error": "Please enter a question."
        }), 400

    history = session.get("chat_history", [])

    try:
        result = answer_question(question, history)

        history.append({
            "question": question,
            "answer": result["answer"]
        })

        session["chat_history"] = history[-10:]

        return jsonify(result)

    except Exception:
        # Keep detailed exception information in server logs only.
        app.logger.exception("Chat request failed")

        return jsonify({
            "error": (
                "I couldn't complete that request. "
                "Please try again later."
            )
        }), 500


@app.get("/api/history")
def get_chat_history():
    history = session.get("chat_history", [])
    return jsonify({"history": history})


@app.post("/api/reset")
def reset_chat():
    session.pop("chat_history", None)
    return jsonify({"ok": True})


if __name__ == "__main__":
    app.run(
        host=os.getenv("HOST", "127.0.0.1"),
        port=int(os.getenv("PORT", "5000")),
        debug=os.getenv("FLASK_DEBUG", "false").lower() == "true"
    )
