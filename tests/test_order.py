import requests
import allure
import pytest
import generet

from data import DataOrder,Urls




class TestOrder:

    @allure.title("Создание заказа с цветом: {color}")
    @pytest.mark.parametrize('color', DataOrder.ORDER_COLORS)
    def test_one_of_the_flowers(self,color):

        order_body = generet.generated_order_body()
        order_body['color'] = color

        response = requests.post(f'{Urls.BASE_URL}{Urls.CREATED_ORDER}', json=order_body)
        
        assert response.status_code == 201
        assert "track" in response.json()
