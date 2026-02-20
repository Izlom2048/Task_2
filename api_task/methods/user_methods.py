import allure
import requests
from api_task.data import BASE_URL, AUTH_URL


class UserMethods:

    @allure.step('Создание пользователя')
    def create_user(self, params):
        response = requests.post(f'{BASE_URL}{AUTH_URL}/register', json=params)
        return response.json(), response.status_code

    @allure.step('Удаление пользователя')
    def delete_user(self, params):
        headers = {'Authorization': params}
        response = requests.delete(f'{BASE_URL}{AUTH_URL}/user', headers=headers)
        return response.json(), response.status_code

    @allure.step('Авторизация пользователя')
    def login_user(self, params):
        response = requests.post(f'{BASE_URL}{AUTH_URL}/login', json=params)
        return response.json(), response.status_code

    @allure.step('Изменение данных пользователя')
    def update_user(self, token, params):
        headers = {'Authorization': token}
        response = requests.patch(f'{BASE_URL}{AUTH_URL}/user', headers=headers, json=params)
        return response.json(), response.status_code
