"""Step 1: turn a sentence into numbers (an embedding).

An embedding is a list of numbers that stands for the meaning of a sentence.
Sentences with similar meaning get similar numbers.
The model runs on your laptop: no key, no internet after the first download.

Run:  python 01_first_embedding.py
"""
from sentence_transformers import SentenceTransformer

print("Loading the embedding model. The first run downloads it (about 90 MB).")
model = SentenceTransformer("all-MiniLM-L6-v2")

vector = model.encode("Where is my order?")
print("How many numbers:", len(vector))
print("The first 5:", vector[:5].round(3))

# # A short sentence and a long one both become the same number of numbers.
# for sentence in ["Hi", "Organic vegetables from farms near Mandya arrive every Tuesday and Friday."]:
#     print(f"{len(model.encode(sentence))} numbers for: {sentence}")
