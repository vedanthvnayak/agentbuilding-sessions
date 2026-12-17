"""
STEP 03: Break things on purpose and read what comes back.

What this file does: sends five requests, some of them deliberately wrong, and
prints the status code and the start of each body.

Before you run it, guess the status code for each one.

Run:  python 03_when_it_fails.py
"""

import requests

tests = [
    ("Real PIN", "https://api.zippopotam.us/IN/560011"),
    ("PIN that does not exist", "https://api.zippopotam.us/IN/000000"),
    ("Real currency", "https://api.frankfurter.dev/v2/rate/USD/INR"),
    ("Currency that does not exist", "https://api.frankfurter.dev/v2/rate/XXX/INR"),
    ("Typo in the path", "https://api.frankfurter.dev/v2/rat/USD/INR"),
]

for label, url in tests:
    response = requests.get(url, timeout=15)
    print(f"{label}\n  HTTP {response.status_code}  {response.text}\n")
