"""Step 6: search the policy page, and compare the three ways of chunking.

For each question, each chunking way finds its best chunk.
We check whether that chunk holds the answer, then print a small table.

Run:  python 06_search_chunks.py
"""
from rag_tools import chunk_fixed, chunk_paragraphs, load_model, search
from shop_data import POLICY

# Each question, and words that must be in the chunk for it to hold the answer.
TESTS = [
    ("I ordered at 7 pm. When will it come?", "next morning before 10 am"),
    ("My refund for a cash order, how do I get it?", "store credit"),
    ("How much is the Gold plan?", "Rs 199"),
    ("The curd I got today is spoilt. Can I return it?", "day of delivery"),
]

model = load_model()
ways = {
    "Fixed 200": chunk_fixed(POLICY, 200),
    "Fixed 200, overlap 50": chunk_fixed(POLICY, 200, overlap=50),
    "By paragraph": chunk_paragraphs(POLICY),
}
# print(ways.items())
table = []
for name, chunks in ways.items():
    vectors = model.encode(chunks)
    row = []
    for question, answer in TESTS:
        score, best_chunk = search(question, chunks, vectors, model, top=1)[0]
        row.append("yes" if answer in best_chunk else "NO")
    table.append((name, row))


print(table)

# print("\nDoes the best chunk hold the answer?")
# for number, (question, _) in enumerate(TESTS, start=1):
#     print(f"  Q{number}: {question}")
# print(f"\n{'Chunking':<24}" + "".join(f"Q{n:<5}" for n in range(1, len(TESTS) + 1)))
# for name, row in table:
#     print(f"{name:<24}" + "".join(f"{r:<6}" for r in row))

# print("\nBest chunk for Q1, by paragraph:")
# chunks = ways["By paragraph"]
# score, best_chunk = search(TESTS[0][0], chunks, model.encode(chunks), model, top=1)[0]
# print(f"  ({score:.2f}) {best_chunk}")
