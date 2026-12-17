"""Step 4: semantic FAQ search. Type a question, get the 3 closest FAQ notes.

The FAQ notes are turned into numbers once, at the start.
Each question is turned into numbers and compared with all of them.
If even the best score is low, we say "not sure" instead of guessing.

Run:  python 04_faq_search.py      (type exit to stop)
"""
from rag_tools import load_model, search
from shop_data import FAQS

NOT_SURE_BELOW = 0.40

model = load_model()
faq_vectors = model.encode(FAQS)
print(f"Ready. {len(FAQS)} FAQ notes loaded. Type exit to stop.")
# print(faq_vectors)

while True:
    question = input("\nYour question: ").strip()
    if question.lower() == "exit":
        break
    if not question:
        continue

    results = search(question, FAQS, faq_vectors, model, top=3)
    print(results)
    for score, text in results:
        print(f"  {score:.2f}  {text}")
    if results[0][0] < NOT_SURE_BELOW:
        print("  Not sure. None of the FAQ notes is close. Please call the shop.")
