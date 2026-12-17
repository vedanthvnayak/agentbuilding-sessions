"""Helpers used by files 03 to 06, and again next session. You don't run this file.

load_model()       loads the small embedding model (downloads it the first time)
cosine(a, b)       how close two meanings are, from about 0 (unrelated) to 1 (same)
search(...)        the top matches for a question, best first
chunk_fixed(...)   cuts text every N characters, with an optional overlap
chunk_paragraphs   cuts text at each blank line
"""
import numpy as np
from sentence_transformers import SentenceTransformer

MODEL_NAME = "all-MiniLM-L6-v2"


def load_model():
    print("Loading the embedding model. The first run downloads it (about 90 MB).")
    return SentenceTransformer(MODEL_NAME)


def cosine(a, b):
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))


def search(question, texts, vectors, model, top=3):
    question_vector = model.encode(question)
    scored = [(cosine(question_vector, v), text) for text, v in zip(texts, vectors)]
    scored.sort(reverse=True)
    return scored[:top]


def chunk_fixed(text, size, overlap=0):
    if overlap >= size:
        raise ValueError("overlap must be smaller than size")
    chunks = []
    for start in range(0, len(text), size - overlap):
        chunks.append(text[start:start + size])
        if start + size >= len(text):
            break
    return chunks


def chunk_paragraphs(text):
    return [part.strip() for part in text.split("\n\n") if part.strip()]
