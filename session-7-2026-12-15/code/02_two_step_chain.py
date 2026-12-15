"""Step 2: two chains joined, so one step's answer feeds the next.

Step 1 sums up a customer complaint in one line.
Step 2 writes a polite reply from that summary.

Run:  python 02_two_step_chain.py
"""
import os
import sys

from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    sys.exit("No GEMINI_API_KEY found. Copy .env.example to .env and add your key.")

model = ChatGoogleGenerativeAI(
    model=os.getenv("GEMINI_MODEL", "gemini-3.8-flash"),
    api_key=api_key,
    timeout=60,
)

summary_prompt = ChatPromptTemplate.from_template(
    "Sum up this customer complaint in one line: "
    "what went wrong, and how upset the customer is.\n\nComplaint: {complaint}"
)

reply_prompt = ChatPromptTemplate.from_template(
    "You work at Cauvery Fresh, a grocery shop. Using this summary of a complaint, "
    "write a polite reply to the customer in at most 4 lines. "
    "Say sorry and offer one clear next step.\n\nSummary: {summary}"
)

summary_chain = summary_prompt | model | StrOutputParser()
reply_chain = reply_prompt | model | StrOutputParser()

complaint = (
    "I ordered 5 kg rice yesterday and got only 4 kg. This is the second time! "
    "Guests are coming tonight and now I have to go to another shop."
)

# # Way 1: run the steps one by one, so you can see the middle.
# summary = summary_chain.invoke({"complaint": complaint})
# print("Step 1, summary:", summary, "\n")
# reply = reply_chain.invoke({"summary": summary})
# print("Step 2, reply:", reply, "\n")

# Way 2: join both chains into one flow. Step 1's answer fills {summary}.
full_chain = {"summary": summary_chain} | reply_chain

# print("One flow, new complaint:")
print(full_chain.invoke({"complaint": "The milk delivered this morning was sour."}))

review_prompt = ChatPromptTemplate.from_template(
    "Review the reply to the customer's complaint and rate it out of 10. "
    "Briefly explain the rating.\n\n"
    "Complaint: {complaint}\n"
    "Reply: {reply}"
)

review_chain = review_prompt | model | StrOutputParser()

final_chain = RunnablePassthrough.assign(reply=full_chain) | review_chain

print(final_chain.invoke({"complaint": "The milk delivered this morning was sour."}))