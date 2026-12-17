# Session 9: Answer From Your Own Notes (RAG)

Yesterday you built a search that finds the right note by meaning. Today you
save those notes in a vector database, then hand the best ones to Gemini so it
answers customers from the shop's own rules, and says "I don't know" when the
rules don't cover it. That is RAG: find the right text, then let the AI answer
from it.

| File | What you learn | Needs a key? |
| --- | --- | --- |
| `01_save_to_chroma.py` | Save the notes and their numbers in Chroma, a vector database | No |
| `02_search_chroma.py` | Search the saved notes, and filter by label | No |
| `03_rag_answer.py` | RAG as a chain: find notes, then Gemini answers from them | Yes |
| `04_rag_chat.py` | Chat with the shop helper. Type `exit` to stop | Yes |
| `05_local_vs_managed.py` | The same sentences with a local model and with Google's model | Yes |
| `shop_data.py`, `rag_tools.py` | Same as yesterday. You don't run them | – |

Run `01` first: it creates the folder `shop_db`, which the other files read.
Cauvery Fresh, its notes and its rules are made up.

## Setup

You need the environment from yesterday (with `sentence-transformers`).
Activate it, then install today's list. Only Chroma is new; the rest you
already have from earlier sessions, and pip skips them:

```bash
pip install --timeout 120 --retries 10 -r requirements.txt
```

Chroma brings several helper packages, so install before class on good
internet. If it stops with a timeout, run the same line again.

**Your Gemini key:** files 03 to 05 need it. If your `.env` is in the main
folder (two folders up from here), it is found automatically. Otherwise copy
`.env.example` to `.env` in this folder and paste your key from
<https://aistudio.google.com/apikey>. Never paste your key into a `.py` file,
a screenshot or a chat.

## Words used today

| Word | Meaning |
| --- | --- |
| Vector database | Stores text with its embedding, on disk, and finds the closest ones fast |
| Collection | One named group of notes inside the database, like a table |
| Distance | How far apart two meanings are. 0 = same. For cosine, similarity = 1 - distance |
| Metadata | A label stored with each note, like `{"source": "faq"}`, used to filter |
| RAG | Find the right notes, then let the AI answer from them |
| Local embeddings | The model runs on your laptop: free, private, offline |
| Managed embeddings | The model runs on a company's computers: needs a key and the internet |

## If something goes wrong

| What you see | What to do |
| --- | --- |
| `ModuleNotFoundError: chromadb` | Activate your environment, then run `pip install -r requirements.txt` |
| `Collection [cauvery_fresh] does not exist` | Run `01_save_to_chroma.py` first, from this folder |
| `No GEMINI_API_KEY found` | Put `.env` in this folder or the main folder, named exactly `.env` |
| `API key not valid` (400 or 401) | Copy the key into `.env` again, with no spaces or quotes, or create a new one |
| `404` or model not found | Set `GEMINI_MODEL` in `.env` to the chat model that worked for you before |
| `429` or quota | Wait a minute. Each question is one Gemini request |
| The helper gives a wrong answer | Look at the `[found]` lines. If the right note isn't there, fix the search, not the prompt |
| `NOTE: Redirects are currently not supported in MacOs` | Harmless. Some Macs print it when the libraries load |
| Changed `shop_data.py` but answers didn't change | Run `01_save_to_chroma.py` again to save the new notes |
| Old notes still show up after you removed them | `upsert` never deletes. Delete the `shop_db` folder, then run `01` again |
| `404` or model not found in `05` | Change `gemini-embedding-2` in `05` to `gemini-embedding-001` |

## Libraries used

- `chromadb`: the vector database
- `sentence-transformers`, `numpy`: local embeddings, as yesterday
- `langchain-core`, `langchain-google-genai`: the chain and Gemini, as in Session 7
