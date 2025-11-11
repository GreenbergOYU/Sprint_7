import api_methods
import allure


class TestOrdersList:
    @allure.title('Список заказов')
    @allure.description('Проверка, что в тело ответа возвращается список заказов')
    def test_orders_list(self):
        orders_list = api_methods.list_orders()
        assert orders_list.status_code == 200
        assert "orders" in orders_list.json()