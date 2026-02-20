import allure
import pytest
from api_task.data import ingredients, empty_ingredients, ingredients_incorrect_hash
from api_task.methods.order_methods import OrderMethods


class TestCreateOrders:

    @allure.title('Проверка создания заказа неавторизованным пользователем с ингредиентами')
    def test_create_orders_with_ingredients_and_without_auth(self):
        data = ingredients()
        response_data, status_code = OrderMethods().create_order(data)
        assert response_data['success'] == True and status_code == 200

    @allure.title('Проверка создания заказа авторизованным пользователем')
    def test_create_order_auth_user(self, login_user_for_create_order):
        accessToken = login_user_for_create_order
        data = ingredients()
        response_data, status_code = OrderMethods().create_order_auth_user(accessToken, data)
        assert response_data['success'] == True and response_data['order']['status'] == 'done' and status_code == 200

    @pytest.mark.parametrize("data, expected_message, expected_status, allure_title", [
        (empty_ingredients(), 'Ingredient ids must be provided', 400, 'пустыми ингредиентами'),
        (ingredients_incorrect_hash(), 'One or more ids provided are incorrect', 400, 'некорректным хешем ингредиентов')
    ])
    def test_create_order_wit_invalid_ingredients(self, data, expected_message, expected_status, allure_title):
        allure.dynamic.title(f'Проверка создания заказа c {allure_title}')
        response_data, status_code = OrderMethods().create_order(data)
        assert response_data['message'] == expected_message and status_code == expected_status
