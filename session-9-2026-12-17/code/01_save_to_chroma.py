"""Step 1: save the shop's notes in a vector database (Chroma).

Yesterday we turned the notes into numbers on every run, and forgot them at the end.
A vector database stores the text and its numbers on disk, so we embed once
and search many times, even after a restart.

Run:  python 01_save_to_chroma.py      (creates the folder shop_db)
"""
import chromadb

from rag_tools import chunk_paragraphs, load_model
from shop_data import FAQS, POLICY

model = load_model()

# Each note gets an id, its text, and a label saying where it came from.
policy_chunks = chunk_paragraphs(POLICY)
texts = FAQS + policy_chunks
ids = [f"faq-{n}" for n in range(1, len(FAQS) + 1)] + [f"policy-{n}" for n in range(1, len(policy_chunks) + 1)]
labels = [{"source": "faq"}] * len(FAQS) + [{"source": "policy"}] * len(policy_chunks)

client = chromadb.PersistentClient(path="shop_db")
collection = client.get_or_create_collection("cauvery_fresh", configuration={"hnsw": {"space": "cosine"}})

# upsert = add new notes, or replace notes with the same id. Safe to run twice.
collection.upsert(
    ids=ids,
    documents=texts,
    embeddings=model.encode(texts).tolist(),
    metadatas=labels,
)
print(f"Saved. The database now holds {collection.count()} notes in the folder shop_db.")
