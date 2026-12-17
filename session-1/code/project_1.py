#Build a chatbot called "StudyBuddy"
#Interact through terminal
#Chat history should maintained
#Max of 10 user query and 10 AI answers
import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

if not api_key:
    print("Please add the api_key to .env has there is no API_KEY added")
    sys.exit()

client = genai.Client(api_key=api_key)
chat_history=[]

def ask_Ai(question):
    chat_history.append(f"User: {question}")
    #print(chat_history)
    answer= client.models.generate_content(
        model = model,
        contents = chat_history,
        config = types.GenerateContentConfig(
            system_instruction = """you are friendly study buddy. explain 
            questions in simple terms. and answer only questions which are 
            related to study.""",
            temperature=0.1,
            top_p=0.9,
            top_k=40,
        )
    )
    chat_history.append(f"Assistant: {answer.text}")
    if len(chat_history)>4:
        del chat_history[:2]
    #print(chat_history)
    return answer.text

while True:
    question = input("You: ")
    if question.lower()=="exit":
        sys.exit("bye bye!")
    print(ask_Ai(question))


