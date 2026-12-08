"""Step 3: your first agent. Gemini decides when to use the tool.

An agent = a model + tools + a loop:
  1. The model reads the question.
  2. If it needs a tool, it asks for it, with the inputs.
  3. LangChain runs the tool and gives the answer back to the model.
  4. The model writes the final reply.

Run:  python 03_first_agent.py
"""
import os
import sys

from dotenv import load_dotenv
from langchain.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI

from langchain.agents import create_agent


load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    sys.exit("No GEMINI_API_KEY found. Copy .env.example to .env and add your key.")

model = ChatGoogleGenerativeAI(
    model=os.getenv("GEMINI_MODEL", "gemini-3.8-flash"),
    api_key=api_key,
    timeout=60,
)


@tool
def add_numbers(a: float, b: float) -> float:
    """Add two numbers and return the total."""
    # print(f"add tool is called")
    return a + b

@tool
def sub_numbers(a: float, b: float) -> float:
    """Subtracts two numbers and returns the total."""
    return a - b

agent = create_agent(
    model=model,
    tools=[add_numbers,sub_numbers],
    system_prompt="""You are a helpful assistant. Always 
    use the add_numbers tool to add numbers. And use sub_numbers for subtraction""",
)

question = """solve 10 *20 -10. The correct answer is 180. can you confirm"""

# print("You:", question)
result = agent.invoke({"messages": [{"role": "user", "content": question}]})

# print(result)


# result["messages"] holds every step. Print each one to watch the agent think.
print("\n--- What happened, step by step ---")
for message in result["messages"]:
    if message.type == "human":
        print("You asked:     ", message.text)
    elif message.type == "ai" and message.tool_calls:
        for call in message.tool_calls:
            print("Gemini asked:  ", call["name"], call["args"])
    elif message.type == "tool":
        print("Tool answered: ", message.text)
    elif message.type == "ai":
        print("Gemini replied:", message.text)
