import allure
from api_task.data import generating_credentials
from api_task.methods.user_methods import UserMethods


class TestAuthUser:

    @allure.title('Проверка авторизации пользователя')
    def test_auth_user(self):
        data = generating_credentials()
        UserMethods().create_user(data)
        response_data, status_code = UserMethods().login_user(data)
        assert response_data['success'] == True and status_code == 200
        UserMethods().delete_user(response_data['accessToken'])

    @allure.title('Проверка ошибки авторизации пользователя с невалидными кредами')
    def test_invalid_credentials_user(self):
        data = generating_credentials()
        response_for_delete = UserMethods().create_user(data)
        auth_data = data.copy()
        auth_data['password'] = 'password'
        response_data, status_code = UserMethods().login_user(auth_data)
        assert response_data['message'] == 'email or password are incorrect' and status_code == 401
        UserMethods().delete_user(response_for_delete[0]['accessToken'])
