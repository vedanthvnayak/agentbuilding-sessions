# Session 8: Search by Meaning

A customer types "my parcel has not reached yet". Your FAQ says "How do I track
my order?". No word matches, but the meaning does. Today you build a search that
finds answers by meaning. This is the first half of RAG; next session we add
the AI that writes the answer.

| File | What you learn |
| --- | --- |
| `01_first_embedding.py` | Turn a sentence into numbers (an embedding) |
| `02_similarity.py` | Measure how close two meanings are: cosine, dot product, distance |
| `03_keyword_vs_semantic.py` | Keyword search misses, search by meaning finds |
| `04_faq_search.py` | Ask any question, get the 3 closest FAQ notes. Type `exit` to stop |
| `05_chunking.py` | Cut a long page into chunks, three ways |
| `06_search_chunks.py` | Search the chunks, and compare the three ways in a table |
| `shop_data.py` | The FAQ notes and the policy page. You don't run it |
| `rag_tools.py` | Helpers used by 03 to 06. You don't run it |

Cauvery Fresh, its FAQ and its policy page are made up.

**No API key needed today.** The model runs on your own laptop.

## Setup (do this before class)

The install is large (about 1 GB, mostly PyTorch) and the first run downloads
the model (about 90 MB), so do both at home on good internet.

You need **Python 3.10 or newer**. Check with `python --version`.

**Option A: you still have the `.venv` from Session 3** (in the main folder,
two folders up from here). Activate it and add today's libraries:

```bash
source ../../.venv/bin/activate        # Mac / Linux
pip install -r requirements.txt
```

```bat
..\..\.venv\Scripts\activate           :: Windows
pip install -r requirements.txt
```

**Option B: a new one, just for today**

```bash
python3 -m venv .venv                   # Mac / Linux
source .venv/bin/activate
pip install -r requirements.txt
```

```bat
python -m venv .venv                    :: Windows
.venv\Scripts\activate
pip install -r requirements.txt
```

Then run `python 01_first_embedding.py` once, so the model downloads before class.

## What you will see the first time

| Message | Meaning |
| --- | --- |
| `You are sending unauthenticated requests to the HF Hub` | Harmless. The model comes from Hugging Face, a free model library. No account needed |
| `Loading weights: 100%` | The model is loading. You see this on every run |
| A long pause on the first run | The 90 MB download. Later runs start in a few seconds |

## Words used today

| Word | Meaning |
| --- | --- |
| Embedding | A list of numbers that stands for the meaning of a sentence. Here, 384 numbers |
| Embedding model | The program that turns a sentence into those numbers |
| Cosine similarity | How close two meanings are. Near 1 = same meaning, near 0 = unrelated |
| Distance | Another way to compare. Lower = closer |
| Keyword search | Finds text with the same words |
| Semantic search | Finds text with the same meaning |
| Chunk | A small piece of a long page |
| Overlap | Each chunk repeats the end of the one before, so nothing is cut in half |

## If something goes wrong

| What you see | What to do |
| --- | --- |
| `ModuleNotFoundError: sentence_transformers` | Activate `.venv`, then run `pip install -r requirements.txt` |
| pip stops with `incomplete-download` or a timeout | Slow internet. Run the same `pip install` again; it continues from where it stopped |
| Install fails on an older Intel Mac | Pair with a classmate for today |
| Error downloading the model, no internet | Connect once to download it. After that it works offline |
| `python` is not recognised (Windows) | Use `py` instead of `python` |
| `running scripts is disabled` (PowerShell) | Run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`, then activate again |
| Your scores differ a little from the slides | Normal. Small differences come from library versions and the computer |

## Libraries used

- `sentence-transformers`: loads the embedding model `all-MiniLM-L6-v2` and turns text into numbers
- `numpy`: maths on lists of numbers (cosine, dot product, distance)
