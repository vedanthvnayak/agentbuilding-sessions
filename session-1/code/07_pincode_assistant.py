"""
STEP 07: Today's build. Two APIs working together.

What this file does: a customer types a PIN at checkout. The PIN API supplies the
facts (no key needed) and Gemini writes the confirmation message in English and
Kannada (key needed). If the PIN is not found, we stop before calling Gemini.

Run:  python 07_pincode_assistant.py
"""

import os
import sys

import requests
from dotenv import load_dotenv

# Lets Windows terminals print Kannada without crashing.
sys.stdout.reconfigure(encoding="utf-8")

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

if not api_key:
    sys.exit("No GEMINI_API_KEY found. Copy .env.example to .env and add your key.")

# API 1: get the facts. No key needed.
pincode = input("Customer's PIN code: ").strip()
lookup = requests.get(f"https://api.zippopotam.us/IN/{pincode}", timeout=15)

# No facts means no Gemini call, so we spend nothing and it has nothing to guess.
if lookup.status_code != 200:
    sys.exit(
        f"HTTP {lookup.status_code}: PIN not in this API's data, so Gemini was not "
        "called. Try 560011 or 575004."
    )

places = lookup.json()["places"]
facts = [f'{place["place name"]}, {place["state"]}' for place in places]
print("\nFacts from the PIN API:", facts)

# API 2: turn the facts into a message. Key needed.
prompt = (
    "You write short checkout messages for an Indian grocery delivery app.\n"
    f"The customer entered PIN {pincode}. Using only the places listed below, ask "
    "them to confirm their area. Do not promise a delivery date.\n"
    "Write one sentence in English, then the same sentence in Kannada.\n\n"
    f"Places: {facts}"
)

reply = requests.post(
    f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
    headers={"x-goog-api-key": api_key},
    json={"contents": [{"parts": [{"text": prompt}]}]},
    timeout=60,
)

if reply.status_code != 200:
    sys.exit(f"HTTP {reply.status_code}: {reply.json()['error']['message']}")

print("\nMessage from Gemini:")
print(reply.json()["candidates"][0]["content"]["parts"][0]["text"])
