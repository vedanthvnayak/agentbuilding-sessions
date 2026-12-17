from google import genai
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

client = genai.Client(api_key=api_key)


answer = client.models.generate_content(
        model = model,
        contents = "hi how are you",
    )

print(answer.text)