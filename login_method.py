import requests
import allure

from data import Urls




class LoginMethod:
    
    @allure.step("Получаем id курьера")
    def create_id(login, password):
        
        response = requests.post(f'{Urls.BASE_URL}{Urls.ID_COURIER}', json=
                                  {'login': login, 
                                   'password': password
                                  })
        print(response.json()['id'])
        return response.json()['id']
    
    @allure.step("Пост запрос логирования курьера")
    def log_in_courier(login, password):
        
        response = requests.post(f'{Urls.BASE_URL}{Urls.ID_COURIER}', json=
                                  {'login': login, 
                                   'password': password
                                  })
        return  response
    
     
