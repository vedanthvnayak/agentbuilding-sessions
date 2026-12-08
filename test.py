# customer care agent
# oredr issuesolving aget
# user input - item not delivered , missing iteam

# tool to get status of oredr 
# product detaisl tool
# phone to fetch order details 
from langchain.tools import tool

users={"usr1":{"name":"vedanth","order_id":"ord1","phone":"1234567890"}}
orders={"ord1":{"items":["r001","o998"],"status":"in_transit"}}
products={"r001":{"name":"rice","price":234},"o998":{"name":"oil","price":450}}

# @tool
def get_order_status(ord_id:str)->str:
    """this function takes order id and returs its status"""
    return orders.get(ord_id).get("status")

print(get_order_status("123er"))

@tool
def get_prducts_details(product_id:str) -> dict:
    """this function takes prodcut id and returs its details"""
    return products.get(product_id)
