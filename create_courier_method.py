import requests
import allure

from data import Urls

class CreateCourier:

    @allure.step("Пост запрос создания курьера")
    def create_courier(body):
        
        return requests.post(f'{Urls.BASE_URL}{Urls.CREATED_COURIER}', json=body)

        