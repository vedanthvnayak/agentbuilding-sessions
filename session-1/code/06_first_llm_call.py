# import os
# import sys

# import requests
# from dotenv import load_dotenv

# load_dotenv()
# api_key = os.getenv("GEMINI_API_KEY")
# model = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

# if not api_key:
#     sys.exit("No GEMINI_API_KEY found. Copy .env.example to .env and add your key.")

# url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
# headers = {"x-goog-api-key": api_key}
# body = {
#     "contents": [
#         {"parts": [{"text": "Explain what an API is to a Bengaluru auto driver, in two sentences."}]}
#     ]
# }

# # json=body converts the dictionary to JSON and sets the Content-Type header.
# response = requests.post(url, headers=headers, json=body, timeout=60)

# if response.status_code != 200:
#     sys.exit(f"HTTP {response.status_code}: {response.json()['error']['message']}")

# data = response.json()
# # print(data)
# print(data["candidates"][0]["content"]["parts"][0]["text"])
# print("\nTokens used:", data["usageMetadata"]["totalTokenCount"])

from dotenv import load_dotenv
import os
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)


def ai_respo_func(question):

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=question,
    )
    return response.text

chat_histry= []

chat_histry.append(ai_respo_func("hi my name is ved"))
print(ai_respo_func(chat_histry[0] + "what is my name"))
# print(chat_histry)
