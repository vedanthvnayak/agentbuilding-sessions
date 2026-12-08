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
def write_a_story():
    """this function takes no parameter and returns a full story"""
    return "this is a red apple falling from tree"

agent = create_agent(
    model=model,
    tools=[write_a_story],
    system_prompt="""You are a helpful assistant. Always 
    use the write_a_story tool to generate a story and see that if you can improve it""",
)

question = """can you write me a story"""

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
