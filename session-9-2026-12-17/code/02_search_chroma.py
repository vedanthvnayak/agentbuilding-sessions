"""Step 2: search the saved notes. Only the question is turned into numbers now.

Chroma returns a distance: 0 means the same meaning, bigger means further away.
For cosine, distance = 1 - similarity, so we turn it back into yesterday's score.

Run:  python 02_search_chroma.py      (run 01 first)
"""
import chromadb

from rag_tools import load_model

model = load_model()
client = chromadb.PersistentClient(path="shop_db")
collection = client.get_collection("cauvery_fresh")
print(f"Opened the database: {collection.count()} notes.")


def show(question, only=None):
    results = collection.query(
        query_embeddings=model.encode([question]).tolist(),
        n_results=3,
        where={"source": only} if only else None,
    )
    print(f"\nQuestion: {question}" + (f"   (only {only} notes)" if only else ""))
    for text, label, distance in zip(results["documents"][0], results["metadatas"][0], results["distances"][0]):
        print(f"  {1 - distance:.2f}  [{label['source']}] {text[:70]}")


# show("My parcel has not reached yet")
# show("I ordered at 7 pm. When will it come?")
show("I ordered at 7 pm. When will it come?", only="policy")
