import json
from langchain.tools import tool
with open('orders.json','r') as f:
    data=json.load(f)
@tool
def get_customer_id(customer_name: str)->str:
    """Returns the customer id for a given customer name"""
    for customer_id in data.keys():
        if data[customer_id]['name']==customer_name:
            return customer_id
    return None
@tool
def get_all_orders(customer_id: str)-> list:
    """Returns all orders for a given customer id"""
    return data[customer_id]['orders']
@tool
def get_order_details(customer_id: str,order_id: str)-> dict:
    """Returns the order details for a given customer id and order id"""
    for order in data[customer_id]['orders']:
        if order['order_id']==order_id:
            return order
    return None

