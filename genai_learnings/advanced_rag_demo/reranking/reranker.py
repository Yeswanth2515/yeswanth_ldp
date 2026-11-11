
from sentence_transformers import CrossEncoder


MODEL_NAME = "cross-encoder/ms-marco-MiniLM-L-6-v2"


def load_reranker():
    """Load the pretrained cross-encoder model."""
    print("Loading cross-encoder reranker...")
    model = CrossEncoder(MODEL_NAME)
    print("Reranker loaded successfully.")
    return model


def rerank_documents(model, query, documents):
    """
    Score documents against the query
    and return them in relevance order.
    """
    pairs = [
        (query, document)
        for document in documents
    ]
    scores = model.predict(pairs)
    ranked_results = sorted(
        zip(documents, scores),
        key=lambda item: float(item[1]),
        reverse=True
    )
    return ranked_results
