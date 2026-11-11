from flask import Flask, render_template, request, jsonify
from search_engine import search_products

app = Flask(__name__)

@app.get('/')
def home():
    return render_template('index.html')

@app.post('/api/chat')
def chat():
    data = request.get_json(silent=True) or {}
    message = str(data.get('message', '')).strip()
    if not message:
        return jsonify({'reply': 'Please enter a product or describe what you are looking for.', 'products': []}), 400
    try:
        return jsonify(search_products(message))
    except Exception:
        app.logger.exception('Product search failed')
        return jsonify({'reply': 'Sorry, product search failed. Check Ollama, Pinecone configuration, and the server terminal.', 'products': []}), 500

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
