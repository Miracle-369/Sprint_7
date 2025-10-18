import allure
import pytest 
import requests

from data import Urls

class TestGetOrder:

    @allure.title('Получаем список заказов')
    def test_get_order_list(self):

        response = requests.get(f'{Urls.BASE_URL}{Urls.GET_ORDER}')

        assert response.status_code == 200
        assert 'orders' in response.json()