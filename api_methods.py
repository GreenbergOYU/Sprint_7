import requests
import URL
import allure

@allure.step('Запрос на создание курьера')
def create_courier(courier_data):
    return requests.post(URL.create_courier, data=courier_data)

@allure.step('Запрос на удаление курьера')
def delete_courier(courier_id):
    return requests.delete(URL.delete_courier + str(courier_id))

@allure.step('Запрос на логин курьера')
def login_courier(login_data):
    return requests.post(URL.login_courier, data=login_data)

@allure.step('Запрос на создание заказа')
def create_order(order_data):
    return requests.post(URL.create_order, json=order_data)

@allure.step('Запрос на список заказов')
def list_orders():
    return requests.get(URL.list_orders)
