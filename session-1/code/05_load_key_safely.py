
import os
import sys

import requests

from dotenv import load_dotenv

# Reads .env and makes its values available through os.getenv().
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    sys.exit("No GEMINI_API_KEY found. Copy .env.example to .env and add your key.")
    
response = requests.get(
    "https://generativelanguage.googleapis.com/v1beta/models",
    headers={"x-goog-api-key": api_key},
    timeout=15,
)

if response.status_code != 200:
    sys.exit(f"HTTP {response.status_code}: {response.json()['error']['message']}")



print("Your key works. Flash models it can use:\n")
for model in response.json()["models"]:
    if "flash" in model["name"]:
        print(" ", model["name"])
