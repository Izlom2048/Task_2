import pytest

from api_task.data import generating_credentials, ingredients
from api_task.methods.order_methods import OrderMethods
from api_task.methods.user_methods import UserMethods


@pytest.fixture
def login_user_for_create_order():
    data = generating_credentials()
    response_data, status_code = UserMethods().create_user(data)
    yield response_data['accessToken']
    UserMethods().delete_user(response_data['accessToken'])

@pytest.fixture
def login_user_for_get_order():
    data = generating_credentials()
    response_data, status_code = UserMethods().create_user(data)
    token = response_data['accessToken']
    OrderMethods().create_order_auth_user(token, ingredients())
    yield response_data['accessToken']
    UserMethods().delete_user(response_data['accessToken'])