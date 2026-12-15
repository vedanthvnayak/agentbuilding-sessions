"""Step 6: chat with the support agent yourself. Type "exit" to stop.

Same agent as file 05. Your name picks your memory, so try two names.
Orders you can ask about: CF101, CF102, CF103.

Run:  python 06_chat_with_support.py
"""
import os
import sys

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.checkpoint.memory import InMemorySaver

from shop_tools import check_order, raise_complaint

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    sys.exit("No GEMINI_API_KEY found. Copy .env.example to .env and add your key.")

model = ChatGoogleGenerativeAI(
    model=os.getenv("GEMINI_MODEL", "gemini-3.8-flash"),
    api_key=api_key,
    timeout=60,
)

agent = create_agent(
    model=model,
    tools=[check_order, raise_complaint],
    system_prompt=(
        "You are the customer support helper at Cauvery Fresh, a grocery shop. "
        "Always use check_order for questions about an order. Never guess. "
        "If an order has a problem, use raise_complaint and tell the customer the ticket number. "
        "If there is no order number, ask for it. "
        "Reply politely in simple English, in at most 3 lines."
    ),
    checkpointer=InMemorySaver(),
)

print("Cauvery Fresh support. Type 'exit' to stop, or 'switch' to change customer.\n")
name = input("Your name: ").strip() or "Guest"
while True:
    message = input(f"{name}: ").strip()
    if message.lower() in ("exit", "quit"):
        print("Bye!")
        break
    if message.lower() == "switch":
        name = input("New name: ").strip() or "Guest"
        continue
    if not message:
        continue
    result = agent.invoke(
        {"messages": [{"role": "user", "content": message}]},
        config={"configurable": {"thread_id": name}},
    )
    print("Agent:", result["messages"][-1].text, "\n")
