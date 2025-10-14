
import allure
import requests

from data import Urls
from conftest import *

from create_courier_method import CreateCourier

class TestCreateCourier:

    @allure.step("Курьера можно создать")
    def test_courier_can_be_created(self, gener_courier_data):
        
        self.courier = CreateCourier.create_courier(gener_courier_data[0])

        assert self.courier.status_code == 201 
        assert self.courier.json() == {"ok": True}

    @allure.step("Нельзя создать курьера с одинаковым логином")
    def test_courier_create_duplicate(self, gener_courier_data):

        self.courier_gen = CreateCourier.create_courier(gener_courier_data[0])

        self.courier_duble = CreateCourier.create_courier(gener_courier_data[0])

        assert self.courier_duble.status_code == 409
        assert self.courier_duble.json()['message'] == "Этот логин уже используется. Попробуйте другой."
    
    @allure.step('Попытка создать курьера без обязательного поля login')
    def test_courier_create_without_login_field(self, gener_courier_data_not_login):

        self.courier_gen = CreateCourier.create_courier(gener_courier_data_not_login[0])

        assert self.courier_gen.status_code == 400
        assert self.courier_gen.json()['message'] == "Недостаточно данных для создания учетной записи" 
    

        

        




        



