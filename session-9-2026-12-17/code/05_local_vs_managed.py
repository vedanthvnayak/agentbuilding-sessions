"""Step 5: local vs managed embeddings, on the same sentences.

Local:   all-MiniLM-L6-v2 runs on your laptop. Free, private, works offline.
Managed: Google's gemini-embedding-2 runs on Google's computers. Needs a key and the internet.

Run:  python 05_local_vs_managed.py      (needs your Gemini key)
"""
import os
import sys
import time

from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings

from rag_tools import cosine, load_model

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    sys.exit("No GEMINI_API_KEY found. Copy .env.example to .env and add your key.")

sentences = ["Where is my order?", "Track my delivery", "What is the price of rice?"]

local = load_model()
start = time.time()
local_vectors = local.encode(sentences)
local_seconds = time.time() - start

managed = GoogleGenerativeAIEmbeddings(model="gemini-embedding-2", api_key=api_key)
start = time.time()
managed_vectors = managed.embed_documents(sentences)
managed_seconds = time.time() - start

for name, vectors, seconds in [("Local  ", local_vectors, local_seconds), ("Managed", managed_vectors, managed_seconds)]:
    print(f"\n{name}: {len(vectors[0])} numbers per sentence, {seconds:.2f} seconds for 3 sentences")
    print(f"  order vs track: {cosine(vectors[0], vectors[1]):.2f}")
    print(f"  order vs rice : {cosine(vectors[0], vectors[2]):.2f}")
