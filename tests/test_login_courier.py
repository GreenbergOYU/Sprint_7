
import allure
import api_methods
import pytest

class TestLoginCourier:
    @allure.title('Успешная авторизация курьера')
    @allure.description('Проверка, что успешный запрос возвращает id курьера')
    def test_login_courier(self, courier_login_data):
        login_response = api_methods.login_courier(courier_login_data)
        assert login_response.status_code == 200
        assert "id" in login_response.json()

    @allure.title('Ошибка авторизации курьера, неверные данные')
    @allure.description('Проверка, что система вернёт ошибку, если неправильно указать логин или пароль')
    @pytest.mark.parametrize('failed_field', ['login', 'password'])   
    def test_failed_login_courier(self, courier_login_data, failed_field):
        courier_login_data[failed_field] = courier_login_data[failed_field][::-1]
        login_response = api_methods.login_courier(courier_login_data)
        assert login_response.status_code == 404
        assert login_response.json()['message'] == "Учетная запись не найдена"
    
    @allure.title('Ошибка авторизации курьера отсутствие данные')
    @allure.description('Проверка, если при авторизации не заполнено одно из обязательных полей, система вернёт ошибку')
    @pytest.mark.parametrize('empty_field', ['login', 'password'])   
    def test_failed_empty_courier(self, courier_login_data, empty_field):
        courier_login_data[empty_field] = ""
        login_response = api_methods.login_courier(courier_login_data)
        assert login_response.status_code == 400
        assert login_response.json()['message'] == "Недостаточно данных для входа"