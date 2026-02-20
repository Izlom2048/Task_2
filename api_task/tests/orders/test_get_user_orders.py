import allure
from api_task.methods.get_orders_methods import GetOrderMethods


class TestGetUserOrders:

    @allure.title('Проверка получения заказов авторизованным пользователем')
    def test_get_orders(self, login_user_for_get_order):
        accessToken = login_user_for_get_order
        response_data, status_code = GetOrderMethods().get_order_with_auth(accessToken)
        assert response_data['orders'][0]['name'] == 'Флюоресцентный бессмертный бургер' and status_code == 200

    @allure.title('Проверка ошибки получения заказов неавторизованным пользователем')
    def test_get_order_without_auth(self):
        response_data, status_code = GetOrderMethods().get_order_with_auth()
        assert response_data['message'] == 'You should be authorised' and status_code == 401
