
import allure
import api_methods
import pytest


class TestCreateCourier:
    @allure.title('Создание курьера')
    @allure.description('Проверка, что курьер создан успешно')
    def test_create_courier(self, courier_data):
        response = api_methods.create_courier(courier_data)
        assert response.status_code == 201
        assert response.json() == {"ok": True}
    
    @allure.title('Создание двух одинаковых курьеров')
    @allure.description('Проверка, что нельзя создать двух курьеров с одиаковыми данными')
    def test_create_existing_courier(self, courier_data):
        response1 = api_methods.create_courier(courier_data)
        assert response1.status_code == 201
        assert response1.json() == {"ok": True}
        response2 = api_methods.create_courier(courier_data)
        assert response2.status_code == 409
        assert response2.json()['message'] == "Этот логин уже используется. Попробуйте другой."
    
    @allure.title('Создание курьера с одним обязательным')
    @allure.description('Проверка невозможности регистрации курьера без заполнения одного из полей')
    @pytest.mark.parametrize('empty_field', ['login', 'password'])
    def test_create_courier_without_required_field(self, courier_data,empty_field):
        courier_data[empty_field] = ""
        response = api_methods.create_courier(courier_data)
        assert response.status_code == 400
        assert response.json()['message'] == "Недостаточно данных для создания учетной записи"
