import requests

from data import Urls

class DelCourierMethod:

    @staticmethod
    def delete_courier(courier_id):
        
        return requests.delete(f'{Urls.BASE_URL}{Urls.DELETE_COURIER}{courier_id}')
        