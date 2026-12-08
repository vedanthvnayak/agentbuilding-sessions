# Session 3: Your First AI Agent

Run these files in order. Each one adds one idea to the last.

| File | What you learn | Needs a key? |
| --- | --- | --- |
| `01_langchain_hello.py` | Talk to Gemini through LangChain | Yes |
| `02_first_tool.py` | Build a tool with `@tool` and see what the AI is shown | No |
| `03_first_agent.py` | Give the tool to Gemini, and print every step the agent takes | Yes |
| `04_shop_agent.py` | Three tools working together to make a bill | Yes |
| `05_chat_with_agent.py` | Chat with the shop agent. Type `exit` to stop | Yes |

Cauvery Fresh, its prices and its customers are made up.

## Setup

You need **Python 3.10 or newer**. Check with `python --version`.
If pip says `No matching distribution found for langchain`, your Python is too old.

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

The last line reuses your Gemini key from Session 1. If you don't have it,
copy `.env.example` to `.env` and paste your key from
<https://aistudio.google.com/apikey>. Never paste your key into a `.py` file,
a screenshot or a chat.

## If something goes wrong

| What you see | What to do |
| --- | --- |
| `GoogleAuthenticationError ... 401 ... API key not valid` | Copy the key into `.env` again, with no spaces or quotes, or create a new one |
| `No GEMINI_API_KEY found` | `.env` must be in this folder, named exactly `.env`, not `.env.txt` |
| `ModuleNotFoundError` | Activate `.venv`, then run `pip install -r requirements.txt` |
| `404` or model not found | Set `GEMINI_MODEL` in `.env` to the model that worked in Session 1 |
| `429` or quota | Wait a minute. Every tool step is a separate request, so agents use quota faster |
| No `[tool]` lines appear | Gemini answered without the tool. Make the docstring and system prompt clearer |
| `python` is not recognised (Windows) | Use `py` instead of `python` |
| `running scripts is disabled` (PowerShell) | Run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`, then activate again |

## Libraries used

- `langchain`: agents (`create_agent`) and tools (`@tool`)
- `langchain-google-genai`: connects LangChain to Gemini (`ChatGoogleGenerativeAI`)
