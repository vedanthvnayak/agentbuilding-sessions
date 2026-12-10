# # customer care agent
# # oredr issue solving aget
# # user input - item not delivered , missing iteam

# # tool to get status of oredr 
# # product detaisl tool
# # phone to fetch order details 
# import os
# import sys
# from langchain.tools import tool
# from dotenv import load_dotenv
# from langchain.agents import create_agent
# from langchain.tools import tool
# from langchain_google_genai import ChatGoogleGenerativeAI

# load_dotenv()
# api_key = os.getenv("GEMINI_API_KEY")
# if not api_key:
#     sys.exit("No GEMINI_API_KEY found. Copy .env.example to .env and add your key.")

# model = ChatGoogleGenerativeAI(
#     model=os.getenv("GEMINI_MODEL", "gemini-3.8-flash"),
#     api_key=api_key,
#     timeout=60,
# )

# users={"usr1":{"name":"vedanth","order_id":"ord1","phone":"1234567890"}}
# orders={"ord1":{"items":["r001","o998"],"status":"in_transit"}}
# products={"r001":{"name":"rice","price":234},"o998":{"name":"oil","price":450}}

# @tool
# def get_order_status(ord_id:str)->str:
#     """this function takes order id and returs its status"""
#     print(f"get_order_status is called with {ord_id}")
#     return orders.get(ord_id).get("status")


# @tool
# def get_prducts_details(product_id:str) -> dict:
#     """this function takes prodcut id and returs its details"""
#     print(f"get_prducts_details is called with {product_id}")
#     return products.get(product_id)

# @tool
# def get_order_by_phone(phone:str) -> dict:
#     """this funtion takes phone number as input and returns order details of that user"""
#     print(f"get_order_by_phone is called with {phone}")
#     for user in users.values():
#         if user.get("phone") == phone:
#             return orders.get(user.get("order_id"))
#     return "no user found with this number"


# agent = create_agent(
#     model=model,
#     tools=[get_order_status,get_prducts_details,get_order_by_phone],
#     system_prompt=("""
#     You are a helpful customer care agent. You can use the tools to get_order_status, 
#     get_prducts_details and get_order_by_phone. Always use the tools to get the 
#     information. Never guess the information.
#     note : never mention user id , order id or product id to user
# """
#     ),
# )


# conversation_history = []

# print("Customer care agent ready. Type 'exit' or 'quit' to end the conversation.")
# while True:
#     question = input("\nYou: ").strip()
#     if question.lower() in {"exit", "quit"}:
#         print("Goodbye!")
#         break
#     if not question:
#         continue

#     conversation_history.append({"role": "user", "content": question})
#     print(conversation_history)
#     result = agent.invoke({"messages": conversation_history})
#     conversation_history = result["messages"]
#     print("\nGemini:", conversation_history[-1].text)
import requests

# pincode = input("Enter a 6-digit PIN code: ").strip()
# print(type(pincode))

# response = requests.get("http://127.0.0.1:8000/", timeout=15)
# print("HTTP status:", response.headers['content-type'], {response.text})

response = requests.post(
	"http://127.0.0.1:8000/ask",
	json={"text": "hi"},
	timeout=60,
)
print("HTTP status:", response.status_code)
print("Response:", response.json())
