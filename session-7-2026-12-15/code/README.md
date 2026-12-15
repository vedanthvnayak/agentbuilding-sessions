# Session 7: Build a Flow in LangChain

In n8n you joined boxes to make a flow. Today you build the same kind of flow
in Python with LangChain. Run these files in order. Each one adds one idea.

| File | What you learn | Needs a key? |
| --- | --- | --- |
| `01_first_chain.py` | A chain: prompt, then Gemini, then clean text, joined with `\|` | Yes |
| `02_two_step_chain.py` | Two chains joined: sum up a complaint, then write a polite reply | Yes |
| `03_memory.py` | Simple memory: the same questions without and with memory | Yes |
| `shop_tools.py` | Two tools: `check_order` and `raise_complaint`. You don't run it; files 04 to 06 import it | – |
| `04_see_tool_call.py` | Tool calling step by step: Gemini asks, your code runs the tool | Yes |
| `05_support_agent.py` | A support agent with tools, and a separate memory for each customer | Yes |
| `06_chat_with_support.py` | Chat with the support agent. Type `switch` to change customer, `exit` to stop | Yes |

Cauvery Fresh, its orders (CF101, CF102, CF103) and its customers are made up.

## Setup

You need **Python 3.10 or newer**. Check with `python --version`.
These are the same libraries as Session 3, so nothing new to learn here.

**Mac / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp ../../session-1/code/.env .env
```

**Windows**

```bat
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy ..\..\session-1\code\.env .env
```

**Still have Session 3's `.venv`?** These are the same libraries, so you can
skip the install and activate that one instead:
`source ../../session-3/code/.venv/bin/activate` (Mac) or
`..\..\session-3\code\.venv\Scripts\activate` (Windows).

The last line reuses your Gemini key from Session 1. If that key stopped
working, copy the `.env` from whichever later session worked for you. If you
have no `.env` at all, copy `.env.example` to `.env` and paste your key from
<https://aistudio.google.com/apikey>. Never paste your key into a `.py` file,
a screenshot or a chat.

## Words used today

| Word | Meaning |
| --- | --- |
| Chain | Steps joined with `\|`. The answer of one step goes into the next, like boxes in n8n |
| Prompt template | A prompt with blanks in `{curly brackets}`, filled in when you run it |
| Memory | A list of earlier messages, sent again with every new question |
| Tool calling | Gemini replies "please run this tool with these inputs". Your code runs it |
| Agent | Does the tool-calling loop for you, as many times as needed |
| `thread_id` | A name for one conversation. Each customer gets their own memory |

## If something goes wrong

| What you see | What to do |
| --- | --- |
| `No GEMINI_API_KEY found` | `.env` must be in this folder, named exactly `.env`, not `.env.txt` |
| `API key not valid` (400 or 401) | Copy the key into `.env` again, with no spaces or quotes, or create a new one |
| `404` or model not found | Set `GEMINI_MODEL` in `.env` to the model that worked in Session 1 |
| `429` or quota | Wait a minute. Each step and each tool call is a separate request |
| `KeyError` from a prompt | A `{blank}` in the prompt has no value. The names in `invoke({...})` must match |
| `Gemini answered without a tool` in `04` | Make the question mention an order number, like CF102 |
| No `[tool]` lines in `05` or `06` | Gemini answered without a tool. Make the tool's docstring and the system prompt clearer |
| `ModuleNotFoundError` | Activate `.venv`, then run `pip install -r requirements.txt` |
| `python` is not recognised (Windows) | Use `py` instead of `python` |
| `running scripts is disabled` (PowerShell) | Run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`, then activate again |

## Libraries used

- `langchain-core`: prompts (`ChatPromptTemplate`, `MessagesPlaceholder`), `StrOutputParser` and the `|` sign
- `langchain`: agents (`create_agent`) and tools (`@tool`)
- `langgraph`: comes with `langchain`; gives the agent its memory (`InMemorySaver`)
- `langchain-google-genai`: connects LangChain to Gemini
