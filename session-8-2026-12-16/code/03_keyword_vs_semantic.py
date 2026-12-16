"""Step 3: keyword search vs semantic search on the same questions.

Keyword search looks for the same words. Semantic search looks for the same meaning.
Customers rarely use the same words as your FAQ.

Run:  python 03_keyword_vs_semantic.py
"""
from rag_tools import load_model, search
from shop_data import FAQS

SMALL_WORDS = {"i", "my", "me", "a", "an", "the", "is", "are", "do", "you", "your",
               "can", "to", "of", "it", "on", "in", "and", "for", "how", "what", "where", "yet"}


def words(text):
    cleaned = text.lower().replace("?", " ").replace(".", " ").replace(",", " ")
    return set(cleaned.split()) - SMALL_WORDS


def keyword_search(question, texts):
    best_count, best_text = max((len(words(question) & words(t)), t) for t in texts)
    if best_count == 0:
        return "(no FAQ shares a word with this question)"
    return best_text


model = load_model()
faq_vectors = model.encode(FAQS)

questions = [
    "My parcel has not reached yet",
    "Can I pay using GPay?",
    "Do you have chemical-free veggies?",
    "I ordered by mistake, how do I stop it?",
]

for question in questions:
    print(f"\nCustomer: {question}")
    print("  Keyword :", keyword_search(question, FAQS)[:60])
    score, text = search(question, FAQS, faq_vectors, model, top=1)[0]
    print(f"  Semantic: {text[:60]}  (score {score:.2f})")
