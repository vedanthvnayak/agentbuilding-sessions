"""Tools for the Cauvery Fresh support helper, used by files 04, 05 and 06.

Cauvery Fresh, its orders and its customers are made up.
You don't run this file. The others import it.
"""
from langchain.tools import tool

ORDERS = {
    "CF101": "delivered on 14 December: 2 kg rice, 1 litre groundnut oil",
    "CF102": "out for delivery, arriving by 6 pm today: 1 kg dal, 500 g tea",
    "CF103": "packed, leaves the shop tomorrow at 9 am: 5 kg rice, 1 kg sugar",
}
TICKETS = []


@tool
def check_order(order_id: str) -> str:
    """Check the status and items of a Cauvery Fresh order, using its order number, like CF101."""
    print(f"  [tool] check_order ran with order_id={order_id}")
    order_id = order_id.upper().strip()
    status = ORDERS.get(order_id)
    if status is None:
        return f"No order {order_id} found. Order numbers look like CF101."
    return f"Order {order_id} is {status}"


@tool
def raise_complaint(order_id: str, problem: str) -> str:
    """Raise a complaint ticket when a Cauvery Fresh order has a problem, such as a missing, damaged or wrong item."""
    print(f"  [tool] raise_complaint ran with order_id={order_id}, problem={problem}")
    order_id = order_id.upper().strip()
    if order_id not in ORDERS:
        return f"No order {order_id} found, so no ticket was raised."
    ticket = f"TKT-{101 + len(TICKETS)}"
    TICKETS.append({"ticket": ticket, "order_id": order_id, "problem": problem})
    return f"Ticket {ticket} raised for order {order_id}. The shop will call the customer within 24 hours."
