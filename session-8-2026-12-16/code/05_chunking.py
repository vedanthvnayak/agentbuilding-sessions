"""Step 5: cut a long page into chunks, three ways.

A long page is cut into small pieces (chunks) before searching,
so the search can point to the one part that answers the question.

Run:  python 05_chunking.py
"""
from rag_tools import chunk_fixed, chunk_paragraphs
from shop_data import POLICY

print(f"The policy page has {len(POLICY)} characters.")

ways = {
    "Fixed size, 200 characters": chunk_fixed(POLICY, 200),
    "Fixed size, 200 with 50 overlap": chunk_fixed(POLICY, 200, overlap=50),
    "By paragraph": chunk_paragraphs(POLICY),
}

print(ways["By paragraph"])

for name, chunks in ways.items():
    print(f"\n=== {name}: {len(chunks)} chunks ===")
    for number, chunk in enumerate(chunks[:3], start=1):
        print(f"[{number}] {chunk!r}")
    print("...")
# from langchain_text_splitters import RecursiveCharacterTextSplitter

# text_splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=5)
# texts = text_splitter.split_text(POLICY)

# print(texts)