from flask import Flask, jsonify, render_template, request

from agents.agent_runner import AGENT_CONFIG, run_agent


app = Flask(__name__)


@app.get("/")
def index():
    return render_template(
        "index.html",
        agents=AGENT_CONFIG,
        active_agent=None,
    )


@app.get("/agent/<agent_type>")
def agent_page(agent_type):
    if agent_type not in AGENT_CONFIG:
        return render_template("404.html"), 404

    return render_template(
        "index.html",
        agents=AGENT_CONFIG,
        active_agent=agent_type,
    )


@app.post("/api/chat/<agent_type>")
def chat(agent_type):
    if agent_type not in AGENT_CONFIG:
        return jsonify({"error": f"Unknown agent type: {agent_type}"}), 404

    data = request.get_json(silent=True) or {}
    message = (data.get("message") or "").strip()

    if not message:
        return jsonify({"error": "Please enter a message."}), 400

    try:
        result = run_agent(agent_type, message)
        return jsonify({"result": result})

    except Exception as exc:
        app.logger.exception("Agent execution failed")
        return jsonify({
            "error": "The agent could not complete the request.",
            "details": str(exc),
        }), 500


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
