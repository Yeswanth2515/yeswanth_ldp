
from pathlib import Path

import chromadb
import pandas as pd
from sentence_transformers import SentenceTransformer



BASE_DIR = Path(__file__).parent
CSV_PATH = BASE_DIR / "Movies Dataset - Sheet1.csv"

df = pd.read_csv(CSV_PATH)

df = df.dropna(
    subset=["Title", "Description", "Genre", "Director"]
)

print(f"Loaded {len(df)} movies from the dataset.")



print("\nLoading embedding model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

print("Embedding model loaded successfully.")



client = chromadb.PersistentClient(
    path=str(BASE_DIR / "chroma_db")
)

collection = client.get_or_create_collection(
    name="movie_collection"
)



descriptions = df["Description"].astype(str).tolist()

embeddings = model.encode(descriptions).tolist()

ids = [f"movie_{i}" for i in range(len(df))]

documents = descriptions

metadatas = [
    {
        "title": str(row["Title"]),
        "genre": str(row["Genre"]),
        "director": str(row["Director"])
    }
    for _, row in df.iterrows()
]

collection.upsert(
    ids=ids,
    documents=documents,
    embeddings=embeddings,
    metadatas=metadatas
)

print(f"\nStored {collection.count()} movies in ChromaDB.")



print("\n--- Movie Recommendation System ---")

query = input(
    "\nDescribe the kind of movie you want: "
).strip()

if not query:
    print("Please enter a search query.")
    raise SystemExit


query_lower = query.lower()

available_genres = df["Genre"].astype(str).unique()
available_directors = df["Director"].astype(str).unique()

conditions = []

matched_genre = next(
    (
        genre for genre in available_genres
        if genre.lower() in query_lower
    ),
    None
)

matched_director = next(
    (
        director for director in available_directors
        if director.lower() in query_lower
    ),
    None
)

if matched_genre:
    conditions.append({"genre": matched_genre})
    print(f"\nDetected genre: {matched_genre}")

if matched_director:
    conditions.append({"director": matched_director})
    print(f"Detected director: {matched_director}")

if len(conditions) == 1:
    where_filter = conditions[0]
elif len(conditions) > 1:
    where_filter = {"$and": conditions}
else:
    where_filter = None

if where_filter is None:
    print("No genre or director filter detected.")
else:
    print(f"Metadata filter: {where_filter}")



query_embedding = model.encode([query]).tolist()


search_arguments = {
    "query_embeddings": query_embedding,
    "n_results": min(5, collection.count()),
    "include": ["documents", "metadatas", "distances"]
}

if where_filter:
    search_arguments["where"] = where_filter

results = collection.query(**search_arguments)


print("\n--- Top 5 Movie Recommendations ---")

if not results["ids"] or not results["ids"][0]:
    print("No matching movies found.")
else:
    for index, movie_id in enumerate(results["ids"][0]):

        metadata = results["metadatas"][0][index]
        description = results["documents"][0][index]
        distance = results["distances"][0][index]

        print(f"\n{index + 1}. {metadata['title']}")
        print(f"Genre: {metadata['genre']}")
        print(f"Director: {metadata['director']}")
        print(f"Description: {description}")
        print(f"Distance: {distance:.4f}")
