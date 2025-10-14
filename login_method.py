import requests
import conftest

from data import Urls




class LoginMethod:
    
    @staticmethod
    def create_id(login, password):
        
        response = requests.post(f'{Urls.BASE_URL}{Urls.ID_COURIER}', json=
                                  {'login': login, 
                                   'password': password
                                  })
        print(response.json()['id'])
        return response.json()['id']
    
    @staticmethod
    def log_in_courier(login, password):
        
        response = requests.post(f'{Urls.BASE_URL}{Urls.ID_COURIER}', json=
                                  {'login': login, 
                                   'password': password
                                  })
        return  response
    
     
