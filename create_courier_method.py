import requests

from data import Urls

class CreateCourier:

    @staticmethod
    def create_courier(body):
        
        return requests.post(f'{Urls.BASE_URL}{Urls.CREATED_COURIER}', json=body)

        