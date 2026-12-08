"""Step 5: chat with the shop agent. Type your own questions.

It uses the same tools as file 04. Type "exit" to stop.

Run:  python 05_chat_with_agent.py
"""
import os
import sys

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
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

PRICES = {"rice": 62, "dal": 145, "sugar": 45, "oil": 180, "tea": 120}


@tool
def get_price(item: str) -> str:
    """Get the price of one grocery item at Cauvery Fresh, per kg or per litre."""
    print(f"  [tool] get_price ran with item={item}")
    name = item.lower().strip()
    price = PRICES.get(name)
    if price is None:
        return f"Sorry, we don't sell {name}. We sell: {', '.join(PRICES)}."
    return f"{name} costs Rs {price}"


# Maths tools, so the bill is never worked out by guessing.
@tool
def multiply_numbers(a: float, b: float) -> float:
    """Multiply two numbers, for example a price and a quantity."""
    print(f"  [tool] multiply_numbers ran with a={a}, b={b}")
    return a * b


@tool
def add_numbers(a: float, b: float) -> float:
    """Add two numbers and return the total."""
    print(f"  [tool] add_numbers ran with a={a}, b={b}")
    return a + b


agent = create_agent(
    model=model,
    tools=[get_price, multiply_numbers, add_numbers],
    system_prompt=(
        "You are the billing helper at Cauvery Fresh, a grocery shop. "
        "Never guess a price: always use get_price. "
        "Use the maths tools for every calculation. "
        "Reply in simple English and keep it short."
    ),
)

# The list keeps the whole conversation, so the agent remembers earlier questions.
messages = []
print("Cauvery Fresh billing helper. Type 'exit' to stop.\n")
while True:
    question = input("You: ").strip()
    if question.lower() in ("exit", "quit"):
        print("Bye!")
        break
    if not question:
        continue
    messages.append({"role": "user", "content": question})
    result = agent.invoke({"messages": messages})
    messages = result["messages"]
    print("Gemini:", messages[-1].text, "\n")
