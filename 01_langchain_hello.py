"""Step 1: talk to Gemini through LangChain.

LangChain gives every AI model the same simple commands, so this code
would barely change if you switched from Gemini to another model.

Run:  python 01_langchain_hello.py
"""
import os
import sys

from dotenv import load_dotenv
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

reply = model.invoke("In one sentence, what is a kirana shop?")
print(reply.text)
