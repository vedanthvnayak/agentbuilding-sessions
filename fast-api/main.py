# from fastapi import FastAPI

# app = FastAPI()


# @app.get("/")
# def hello_world():
#     return {"welcome to my first srerver"}


# @app.get("/sum")
# def sum(a:int , b:int | None = 10):
#     return {a+b}


"""Ask Gemini through your own API.

Send a question as text, and the API answers using Gemini.
  GET  /ask?text=your question      (easy to try in the browser)
  POST /ask  with {"text": "your question"}   (how other apps would call it)

Install once:  pip install "fastapi[standard]"
Run it from inside the fast-api folder:
  fastapi dev ask_gemini.py
Then open http://127.0.0.1:8000/docs, pick /ask, click "Try it out",
type a question and click "Execute".
"""
import os
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel

# The .env file with your key is one folder up, in session-3/code.
# load_dotenv(Path(__file__).resolve().parent.parent / ".env")
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("No GEMINI_API_KEY found. Check session-3/code/.env")

model = ChatGoogleGenerativeAI(
    model=os.getenv("GEMINI_MODEL", "gemini-3.8-flash"),
    api_key=api_key,
    timeout=60,
)

app = FastAPI(title="Ask Gemini")


# What the user sends, and what we send back. Pydantic checks both.
class Question(BaseModel):
    text: str


class Answer(BaseModel):
    question: str
    answer: str


def get_answer(text):
    """Send the text to Gemini and return its answer, or a clear error."""
    if not text.strip():
        raise HTTPException(status_code=400, detail="Please type a question.")
    try:
        reply = model.invoke(text)
    except Exception as error:
        raise HTTPException(status_code=502, detail=f"Gemini error: {error}")
    return Answer(question=text, answer=reply.text)


@app.get("/")
def print_message():
    return {"message": "Ask me something at /ask?text=your question, or open /docs"}


@app.get("/ask", response_model=Answer)
def ask_in_browser(text: str):
    return get_answer(text)


@app.post("/ask", response_model=Answer)
def ask_from_app(question: Question):
    return get_answer(question.text)
# curl -X POST "http://127.0.0.1:8000/ask" \
#   -H "Content-Type: application/json" \
#   -d '{"text":"What is machine learning?"}'