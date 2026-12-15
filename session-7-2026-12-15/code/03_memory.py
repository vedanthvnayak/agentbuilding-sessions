"""Step 3: simple memory. The same two questions, without and with memory.

Gemini remembers nothing between calls. Memory is just a list of the
earlier messages that we send again with every new question.

Run:  python 03_memory.py
"""
import os
import sys

from dotenv import load_dotenv
from langchain_core.messages import AIMessage, HumanMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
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

# MessagesPlaceholder("history") is a slot where the earlier chat goes.
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are the friendly helper at Cauvery Fresh, a grocery shop. Answer in at most 2 lines."),
    MessagesPlaceholder("history"),
    ("human", "{question}"),
])
chain = prompt | model | StrOutputParser()

questions = [
    "Hi, I'm Kavya. I'm making bisi bele bath for 4 people tonight.",
    "What is my name, and what am I cooking?",
]

print("--- Without memory ---")
for question in questions:
    answer = chain.invoke({"history": [], "question": question})
    print("You:", question)
    print("Gemini:", answer, "\n")

print("--- With memory ---")
history = []
for question in questions:
    answer = chain.invoke({"history": history, "question": question})
    print("You:", question)
    print("Gemini:", answer, "\n")
    # Save both sides of the chat, so the next question can see them.
    history.append(HumanMessage(question))
    history.append(AIMessage(answer))

print(f"The memory now holds {len(history)} messages.")
