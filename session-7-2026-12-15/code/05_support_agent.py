"""Step 5: a support agent with tools and memory for each customer.

The agent checks orders and raises complaint tickets by itself.
Each customer gets their own memory, picked by a thread_id.

Run:  python 05_support_agent.py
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
    checkpointer=InMemorySaver(),  # the memory: one saved chat per thread_id
)


def ask(customer, message):
    """Send one message from one customer. Their name picks their memory."""
    print(f"{customer}: {message}")
    result = agent.invoke(
        {"messages": [{"role": "user", "content": message}]},
        config={"configurable": {"thread_id": customer}},
    )
    print("Agent:", result["messages"][-1].text, "\n")


ask("Kavya", "Hi, where is my order CF102?")
ask("Ravi", "My order CF101 came, but the oil packet was leaking.")
ask("Kavya", "Which order did I ask about, and when will it come?")
