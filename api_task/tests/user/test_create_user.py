import allure
from api_task.data import generating_credentials, auth_miss_name_credentials
from api_task.methods.user_methods import UserMethods


class TestCreateUser:
    @allure.title('Проверка создания пользователя')
    def test_create_user(self):
        data = generating_credentials()
        response_data, status_code = UserMethods().create_user(data)
        assert response_data['success'] == True and status_code == 200
        UserMethods().delete_user(response_data['accessToken'])

    @allure.title('Проверка дедубликации пользователя')
    def test_create_duple_user(self):
        data = generating_credentials()
        response_for_delete = UserMethods().create_user(data)
        response_data, status_code = UserMethods().create_user(data)
        assert response_data['success'] == False and status_code == 403
        UserMethods().delete_user(response_for_delete[0]['accessToken'])

    @allure.title('Проверка ошибки создания пользователя с некорректными кредами')
    def test_create_invalid_user(self):
        data = auth_miss_name_credentials()
        response_data, status_code = UserMethods().create_user(data)
        assert response_data['message'] == 'Email, password and name are required fields' and status_code == 403
