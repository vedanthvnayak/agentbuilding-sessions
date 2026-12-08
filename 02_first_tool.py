"""Step 2: build a tool. No AI here yet.

A tool is a normal Python function with two extras:
  - @tool on top, so LangChain can hand it to an AI
  - a docstring (the text in triple quotes) that tells the AI what it does

Run:  python 02_first_tool.py
"""
from langchain.tools import tool


@tool
def add_numbers(a: int, b: int) -> int:
    """Add two numbers and return the total."""
    print(f"  [tool] add_numbers ran with a={a}, b={b}")
    return a + b



# # This is what the AI will be shown: a name, a description and the inputs.
print("Name:       ", add_numbers.name)
print("Description:", add_numbers.description)
print("Inputs:     ", add_numbers.args)

# You can run a tool yourself. Inputs go in a dictionary.
result = add_numbers.invoke({"a": 25, "b": 17})
print("Result:     ", result)
