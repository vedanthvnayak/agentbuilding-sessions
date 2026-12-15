"""Step 4: tool calling, step by step. Gemini asks, our code runs the tool.

Gemini can't run any code. It only replies "please call check_order
with CF102". Our code runs the tool and sends the result back.
An agent (file 05) does this loop for you.

Run:  python 04_see_tool_call.py
"""
import os
import sys

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI

from shop_tools import check_order

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    sys.exit("No GEMINI_API_KEY found. Copy .env.example to .env and add your key.")

model = ChatGoogleGenerativeAI(
    model=os.getenv("GEMINI_MODEL", "gemini-3.8-flash"),
    api_key=api_key,
    timeout=60,
)

# Tell Gemini which tools exist: their names, descriptions and inputs.
model_with_tools = model.bind_tools([check_order])

question = "Where is my order CF102?"
print("You:", question, "\n")
messages = [HumanMessage(question)]

# 1. Gemini reads the question and decides whether it needs a tool.
reply = model_with_tools.invoke(messages)
if not reply.tool_calls:
    sys.exit(f"Gemini answered without a tool: {reply.text}")

call = reply.tool_calls[0]
print("1. Gemini asks for a tool:", call["name"], "with", call["args"])

# 2. Our code runs the tool. invoke(call) gives back a tool message.
tool_result = check_order.invoke(call)
print("2. Our code ran it and got:", tool_result.content)

# 3. Send the whole chat back, with the tool's result, for the final answer.
messages.extend([reply, tool_result])
final = model_with_tools.invoke(messages)
print("\n3. Gemini's answer:", final.text)
