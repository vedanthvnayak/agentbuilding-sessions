"""Step 2: measure how close two meanings are.

Cosine similarity: close to 1 means same meaning, close to 0 means unrelated.
We work it out by hand with numpy, then check it against the library.

Run:  python 02_similarity.py
"""
import numpy as np
from sentence_transformers import SentenceTransformer

print("Loading the embedding model. The first run downloads it (about 90 MB).")
model = SentenceTransformer("all-MiniLM-L6-v2")


def cosine(a, b):
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))


order = model.encode("Where is my order?")
track = model.encode("Track my delivery")
rice = model.encode("What is the price of rice?")

print("\nCosine similarity (higher = closer in meaning)")
print(f"  order vs track: {cosine(order, track):.2f}")
print(f"  order vs rice : {cosine(order, rice):.2f}")
print(f"  library check : {float(model.similarity(order, track)):.2f}  (same as order vs track)")

print("\nTwo other ways to compare")
print(f"  dot product, order vs track: {np.dot(order, track):.2f}")
print(f"  distance,    order vs track: {np.linalg.norm(order - track):.2f}  (lower = closer)")
print(f"  distance,    order vs rice : {np.linalg.norm(order - rice):.2f}")
