# Reliance Industries Business Analysis Chatbot (Flask)

A Flask-based chat interface connected to the existing RAG workflow:

**Browser → Flask → Dense retrieval + BM25 → Reciprocal Rank Fusion → Milvus → retrieved context → Ollama (`llama3.2:3b`) → answer**

The existing ingestion, retrieval, financial-year context supplementation, and answer-generation code are retained. The chatbot initializes its embedding model, Milvus connection, document cache, and BM25 index once when the first question is submitted.

## Requirements

- Windows 10/11
- Python 3.13 (the existing `.venv313` environment is suitable)
- Ollama installed and running
- Local Ollama model: `llama3.2:3b`
- Existing Milvus Lite database/collection `ril_documents`
- Existing embedding model `sentence-transformers/all-MiniLM-L6-v2` (downloads on first use if not cached)

## Important database location

The retrieval module uses this database path:

`%LOCALAPPDATA%\RIL_Milvus\reliance_business.db`

Keep your existing database at that location. The ZIP intentionally does not include an active Milvus database because database files can be locked while Milvus is running and should not be overwritten during a source-code replacement.

## Setup on Windows PowerShell

1. Extract this ZIP. Open PowerShell in the extracted `business_analysis_rag` folder.
2. Activate the existing parent environment (adjust the path if you extracted elsewhere):

   ```powershell
   ..\.venv313\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation in this terminal:

   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
   ..\.venv313\Scripts\Activate.ps1
   ```

3. Install the Flask dependency and any missing project packages:

   ```powershell
   pip install -r requirements.txt
   ```

4. Confirm Ollama is available and the model is installed:

   ```powershell
   ollama --version
   ollama list
   ```

   If the model is missing, run:

   ```powershell
   ollama pull llama3.2:3b
   ```

5. Start the chatbot:

   ```powershell
   python app.py
   ```

6. Open `http://127.0.0.1:5000` in your browser.

The first question may take longer because the embedding model and document index are loaded. Later questions reuse them.

## Project structure

```text
business_analysis_rag/
├── app.py                     # Flask routes and web application
├── chatbot.py                 # Connects Flask requests to the RAG pipeline
├── requirements.txt
├── README.md
├── documents/                 # Existing source PDFs and text documents
├── generation/
│   └── generate_answer.py     # Existing Ollama prompt and generation
├── ingestion/
│   └── ingest_documents.py    # Existing document ingestion pipeline
├── retrieval/
│   └── retrieve_documents.py  # Existing Milvus + dense + BM25 + RRF
├── templates/
│   └── index.html
└── static/
    ├── chat.js
    └── style.css
```

## API endpoints

- `GET /` — chatbot page
- `GET /health` — simple application health check
- `POST /chat` — accepts JSON `{ "message": "..." }` and returns the generated answer and retrieved source labels

## Troubleshooting

- **Milvus collection not found:** check that the database exists at the path above and contains `ril_documents`. Do not run ingestion unless you intentionally need to rebuild the collection.
- **Ollama connection error:** start the Ollama desktop app/service, then check `ollama list`.
- **Model not found:** run `ollama pull llama3.2:3b`.
- **Slow first response:** model and index initialization happen on the first request; wait for the terminal to report that the chatbot is ready.

This Flask development server binds to `127.0.0.1` and is intended for local use. Do not expose it directly to the public internet.
