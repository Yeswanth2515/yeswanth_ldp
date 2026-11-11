"""Connects the Flask UI to the existing hybrid RAG pipeline."""
from __future__ import annotations

from pathlib import Path

from generation.generate_answer import (
    MODEL_NAME,
    generate_answer,
    supplement_retrieved_context,
)
from retrieval.retrieve_documents import (
    build_bm25_index,
    combine_results_with_rrf,
    connect_to_milvus,
    load_all_documents,
    load_embedding_model,
    retrieve_bm25_documents,
    retrieve_documents,
)


class RAGChatbot:
    def __init__(self):
        self.embedding_model = None
        self.milvus_client = None
        self.documents = None
        self.bm25_index = None

    def initialize(self):
        """Load models and indexes once, on the first chat request."""
        print("\nInitializing Reliance Business Analysis Chatbot...")
        print("Loading embedding model...")
        self.embedding_model = load_embedding_model()
        print("Connecting to Milvus...")
        self.milvus_client = connect_to_milvus()
        print("Loading document chunks...")
        self.documents = load_all_documents(self.milvus_client)
        if not self.documents:
            raise RuntimeError("No document chunks found in the Milvus collection.")
        print("Building BM25 index...")
        self.bm25_index = build_bm25_index(self.documents)
        print(f"Chatbot ready. Loaded {len(self.documents)} chunks; Ollama model: {MODEL_NAME}.")

    def ask(self, question: str) -> dict:
        if self.milvus_client is None:
            self.initialize()

        dense_results = retrieve_documents(
            question, self.embedding_model, self.milvus_client
        )
        bm25_results = retrieve_bm25_documents(
            question, self.documents, self.bm25_index
        )
        fused_results = combine_results_with_rrf(dense_results, bm25_results)
        fused_results = supplement_retrieved_context(
            question, fused_results, self.documents
        )
        answer = generate_answer(question, fused_results)

        sources = []
        seen = set()
        for item in fused_results:
            entity = item.get("entity", {})
            source = Path(str(entity.get("source", "Unknown"))).name
            page = entity.get("page", -1)
            label = f"{source} — page {page + 1}" if isinstance(page, int) and page >= 0 else source
            key = (source, page)
            if key not in seen:
                seen.add(key)
                sources.append({"label": label, "source": source, "page": page})

        return {"answer": answer, "sources": sources, "retrieved_chunks": len(fused_results)}

    def close(self):
        if self.milvus_client is not None:
            self.milvus_client.close()
            self.milvus_client = None
