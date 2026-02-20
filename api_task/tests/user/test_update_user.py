import allure
from api_task.data import generating_credentials, add_prefix_for_data
from api_task.methods.user_methods import UserMethods


class TestUpdateUser:

    @allure.title('Проверка изменения данных пользователя')
    def test_update_user(self):
        data = generating_credentials()
        response_data_for_token = UserMethods().create_user(data)
        token = response_data_for_token[0]['accessToken']
        params = add_prefix_for_data(data)
        response_data, status_code = UserMethods().update_user(token, params)
        assert response_data['user']['email'] == params['email'] and response_data['user']['name'] == params['name'] and status_code == 200
        UserMethods().delete_user(token)

    @allure.title('Проверка ошибки изменения данных неавторизованного пользователя')
    def test_not_update_user(self):
        data = generating_credentials()
        response_data_for_token = UserMethods().create_user(data)
        token = response_data_for_token[0]['accessToken']
        params = add_prefix_for_data(data)
        response_data, status_code = UserMethods().update_user(None, params)
        assert response_data['message'] == 'You should be authorised' and status_code == 401
        UserMethods().delete_user(token)
