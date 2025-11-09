import requests
import URL
import allure

def create_courier(courier_data):
    return requests.post(URL.create_courier, data=courier_data)

def delete_courier(courier_id):
    return requests.delete(URL.delete_courier + str(courier_id))

def login_courier(login_data):
    return requests.post(URL.login_courier, data=login_data)

def create_order(order_data):
    return requests.post(URL.create_order, json=order_data)

def list_orders():
    return requests.get(URL.list_orders)
