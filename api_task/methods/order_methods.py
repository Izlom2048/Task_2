import allure
import requests
from api_task.data import BASE_URL, ORDERS_URL


class OrderMethods:

    @allure.step('Создание заказа')
    def create_order(self, params):
        response = requests.post(f'{BASE_URL}{ORDERS_URL}', json=params)
        return response.json(), response.status_code

    @allure.step('Создание заказа авторизованным пользователем')
    def create_order_auth_user(self, token, params):
        headers = {'Authorization': token}
        response = requests.post(f'{BASE_URL}{ORDERS_URL}', headers=headers, json=params)
        return response.json(), response.status_code
