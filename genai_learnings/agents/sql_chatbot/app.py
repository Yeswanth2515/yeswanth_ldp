
from flask import Flask, jsonify, render_template, request, session
from dotenv import load_dotenv
import os
from sql_chatbot import answer_question

load_dotenv()

app = Flask(__name__)

app.secret_key = os.getenv(
    "FLASK_SECRET_KEY",
    "my_local_flask_secret"
)


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/api/chat")
def chat():
    payload = request.get_json(silent=True) or {}
    question = (payload.get("message") or "").strip()

    if not question:
        return jsonify({"error": "Please enter a question."}), 400

    history = session.get("chat_history", [])

    try:
        result = answer_question(question, history)

        history.append({
            "question": question,
            "answer": result["answer"]
        })

        session["chat_history"] = history[-10:]

        return jsonify(result)

    except Exception as exc:
        app.logger.exception("Chat request failed")

        return jsonify({
            "error": "I couldn't complete that request. Check the server terminal for details.",
            "detail": str(exc)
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
        host="127.0.0.1",
        port=int(os.getenv("PORT", "5000")),
        debug=True
    )
