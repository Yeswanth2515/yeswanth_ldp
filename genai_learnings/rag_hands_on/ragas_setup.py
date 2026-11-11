
from openai import OpenAI

from ragas.llms import llm_factory
from ragas.embeddings import HuggingFaceEmbeddings
from ragas.metrics.collections import (
    Faithfulness,
    ContextRecall,
    AnswerCorrectness,
)


client = OpenAI(
    api_key="ollama",
    base_url="http://localhost:11434/v1",
)

evaluator_llm = llm_factory(
    "llama3.2:3b",
    provider="openai",
    client=client,
)


evaluator_embeddings = HuggingFaceEmbeddings(
    model="sentence-transformers/all-MiniLM-L6-v2",
    use_api=False,
)


faithfulness_metric = Faithfulness(
    llm=evaluator_llm
)

context_recall_metric = ContextRecall(
    llm=evaluator_llm
)

answer_correctness_metric = AnswerCorrectness(
    llm=evaluator_llm,
    embeddings=evaluator_embeddings,
)

print("All three RAGAS metrics initialized successfully!")
