
import random
import string
import api_methods

# метод регистрации нового курьера возвращает список из логина и пароля
# если регистрация не удалась, возвращает пустой список
def generate_courier_data(create_courier=False):
    # метод генерирует строку, состоящую только из букв нижнего регистра, в качестве параметра передаём длину строки
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

    # генерируем логин, пароль и имя курьера
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)

    # собираем тело запроса
    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }
    if create_courier:
        api_methods.create_courier(payload)
        fixture_data = {
            'login': payload['login'],
            'password': payload['password']
            }
    else:
        fixture_data = payload

    return fixture_data

def login_courier(courier_data):
    login_response = api_methods.login_courier(courier_data)
    if login_response.status_code == 404:
        courier_id = None
    else:    
        courier_id = login_response.json().get('id')
    return courier_id

def delete_courier(courier_data):
    courier_id = login_courier(courier_data)
    if courier_id != None:
        res=api_methods.delete_courier(courier_id)
        if res.status_code != 200:
            raise Exception(res.text)