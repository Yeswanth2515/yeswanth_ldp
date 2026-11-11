
import json
import chromadb
import ollama

from sentence_transformers import SentenceTransformer


with open("evaluation_dataset.json", "r", encoding="utf-8") as file:
    dataset = json.load(file)


embedding_model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)


client = chromadb.PersistentClient(path="chroma_db")

collection = client.get_collection(
    name="university_knowledge"
)


evaluation_results = []


for test_case in dataset:

    question = test_case["question"]

    print("\nQuestion:", question)

    query_embedding = embedding_model.encode(question)

    results = collection.query(
        query_embeddings=[query_embedding.tolist()],
        n_results=3
    )

    retrieved_contexts = results["documents"][0]

    context = "\n".join(retrieved_contexts)

    prompt = f"""
    Answer the question using only the context below.

    Context:
    {context}

    Question:
    {question}

    If the answer is not available in the context,
    say that you don't know.
    """

    response = ollama.chat(
        model="llama3.2:3b",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    generated_answer = response["message"]["content"]

    print("Generated answer:", generated_answer)

    evaluation_results.append({
        "question": question,
        "ground_truth": test_case["ground_truth"],
        "reference_contexts": test_case["contexts"],
        "retrieved_contexts": retrieved_contexts,
        "generated_answer": generated_answer
    })


with open("evaluation_results.json", "w", encoding="utf-8") as file:
    json.dump(
        evaluation_results,
        file,
        indent=4,
        ensure_ascii=False
    )

print("\nEvaluation data generated successfully!")
