import allure
import requests
from api_task.data import BASE_URL, ORDERS_URL


class GetOrderMethods:

    @allure.step('Получение заказов, если пользователь авторизован')
    def get_order_with_auth(self, token=None):
        if token is None:
            response = requests.get(f'{BASE_URL}{ORDERS_URL}')
            return response.json(), response.status_code
        headers = {'Authorization': token}
        response = requests.get(f'{BASE_URL}{ORDERS_URL}', headers=headers)
        return response.json(), response.status_code
