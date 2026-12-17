"""Step 3: RAG. Find the right notes, then let Gemini answer from them.

This is a chain, like Session 7's: find notes, fill the prompt, Gemini, clean text.
The prompt tells Gemini to use only the notes, and to say so if the answer isn't there.

Run:  python 03_rag_answer.py      (run 01 first; needs your Gemini key)
"""
import os
import sys

import chromadb
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_google_genai import ChatGoogleGenerativeAI

from rag_tools import load_model

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    sys.exit("No GEMINI_API_KEY found. Copy .env.example to .env and add your key.")

gemini = ChatGoogleGenerativeAI(
    model=os.getenv("GEMINI_MODEL", "gemini-3.8-flash"),
    api_key=api_key,
    timeout=60,
)
embedder = load_model()
collection = chromadb.PersistentClient(path="shop_db").get_collection("cauvery_fresh")


# Step 1 of the chain: find the 3 closest notes and join them into one text.
def find_notes(question):
    results = collection.query(query_embeddings=embedder.encode([question]).tolist(), n_results=3)
    notes = results["documents"][0]
    for note in notes:
        print(f"  [found] {note[:70]}")
    return "\n".join(f"- {note}" for note in notes)


prompt = ChatPromptTemplate.from_template(
    "You are the helper for Cauvery Fresh, a grocery shop. "
    "Answer the customer using ONLY the shop notes below. "
    "If the notes don't have the answer, say: Sorry, I don't know that. Please call the shop. "
    "Answer in at most 2 short sentences.\n\n"
    "Shop notes:\n{notes}\n\n"
    "Customer: {question}"
)

# The question goes to find_notes AND straight into the prompt.
rag_chain = {"notes": find_notes, "question": RunnablePassthrough()} | prompt | gemini | StrOutputParser()

for question in [
    "I ordered at 7 pm. When will it come?",
    "I order about 4 times a month, under Rs 499 each time. Is the Gold plan worth it?",
    "Do you sell mobile phones?",
]:
    print(f"\nCustomer: {question}")
    print("Helper:", rag_chain.invoke(question))
