"""Step 1: your first chain. Prompt, then Gemini, then clean text.

A chain joins steps with the | sign, like nodes joined in n8n.
This one writes WhatsApp offer messages for Cauvery Fresh.

Run:  python 01_first_chain.py
"""
import os
import sys

from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    sys.exit("No GEMINI_API_KEY found. Copy .env.example to .env and add your key.")

model = ChatGoogleGenerativeAI(
    model=os.getenv("GEMINI_MODEL", "gemini-3.8-flash"),
    api_key=api_key,
    timeout=60,
)

# Step 1: a prompt with blanks in {curly brackets}, filled in later.
prompt = ChatPromptTemplate.from_template(
    "Write a short WhatsApp offer message for Cauvery Fresh, a grocery shop. "
    "Item: {item}. Offer: {offer}. "
    "Use simple English, at most 3 lines, and no emojis."
)

# See what the prompt step makes on its own.
# filled = prompt.invoke({"item": "Sona Masoori rice", "offer": "Rs 5 off per kg this Sunday"})
# print("The filled prompt:\n", filled.to_string(), "\n")
# print(filled.to_string())

# # The chain: prompt -> Gemini -> plain text.
chain = prompt | model | StrOutputParser()

print(chain.invoke({"item": "Sona Masoori rice", "offer": "Rs 5 off per kg this Sunday"}))
# print("---")
# print(chain.invoke({"item": "filter coffee powder", "offer": "buy 2, get 1 free"}))
