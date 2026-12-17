# Session 1: REST APIs & Authentication

Run these files in order. Each one adds one idea to the last.

| File | What you learn | Needs a key? |
| --- | --- | --- |
| `01_first_request.py` | Send a GET request and see the response | No |
| `02_your_pincode.py` | Look up your own PIN and read the JSON | No |
| `03_when_it_fails.py` | Read status codes when a request goes wrong | No |
| `04_no_key_no_entry.py` | See how an API refuses a missing or wrong key | No |
| `05_load_key_safely.py` | Load a key from `.env` and make an authenticated request | Yes |
| `06_first_llm_call.py` | Call Gemini with a plain POST request | Yes |
| `07_pincode_assistant.py` | Make two APIs work together | Yes |

## Setup

You need Python 3.9 or newer. Check with `python --version`.

**Mac / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

**Windows**

```bat
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

Run the commands from inside this `code` folder. Files 01 to 04 work without a key.

## Add your key

1. Create a key at <https://aistudio.google.com/apikey>.
2. Open `.env` and replace `paste-your-key-here` with your key.
3. Run `python 05_load_key_safely.py` to check it.

`.env` is listed in `.gitignore`, so Git won't commit it. Never paste your key into a `.py` file, a screenshot or a chat.

## If something goes wrong

| What you see | What to do |
| --- | --- |
| `python` is not recognised (Windows) | Use `py` instead of `python` |
| `running scripts is disabled` (PowerShell) | Run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`, then activate again. Or use Command Prompt |
| `ModuleNotFoundError` | Activate `.venv`, then run `pip install -r requirements.txt` |
| Your real PIN returns 404 | Some real PINs are missing from this API's data. Your code is fine. Use 560011 or 575004 |
| `No GEMINI_API_KEY found` | Check the file is named exactly `.env`, not `.env.txt`, and is in this folder |
| `HTTP 400: API key not valid` | Copy the key again with no spaces or quotes, or create a new one |
| `HTTP 403` | Check that the key was loaded. If it has leaked or been blocked, create a new one |
| `HTTP 404` | The model name has probably changed. Run file 05 and update `GEMINI_MODEL` in `.env` |
| `HTTP 429` | You've hit a rate limit or quota. Wait a minute and try again. If it continues, set `GEMINI_MODEL=gemini-3.5-flash-lite` in `.env` |
| `HTTP 503` | The service is busy. Wait a moment and try again |

## APIs used

- Zippopotam PIN codes: <https://zippopotam.us> (no key)
- Frankfurter currency rates: <https://frankfurter.dev> (no key)
- Google Gemini: <https://ai.google.dev/gemini-api/docs> (key required)
