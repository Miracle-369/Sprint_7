import requests
import allure

from data import Urls

class DelCourierMethod:

    @allure.step('Удаление курьера')
    def delete_courier(courier_id):
        
        return requests.delete(f'{Urls.BASE_URL}{Urls.DELETE_COURIER}{courier_id}')
        