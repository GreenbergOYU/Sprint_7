import allure
import api_methods
import pytest
import data

class TestCreateOrder:
    @allure.title('Создание заказа')
    @allure.description('Проверка, что заказ создается с указанием одного/двумя цветами, без указания цвета')
    @pytest.mark.parametrize('color', [ ['BLACK'], ['GREY'], ['BLACK', 'GREY'], [] ])
    def test_create_order(self, color):
        order_data=data.order_data(color)
        order_response = api_methods.create_order(order_data)
        assert order_response.status_code == 201
        assert "track" in order_response.json()
