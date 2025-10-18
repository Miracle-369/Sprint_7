
import allure
import requests
from login_method import LoginMethod

from data import Urls



class TestLoginCourier():

    @allure.title('Усешная авторизация курьера')
    def test_courier_can_log_in(self, gener_courier_data_login):

        self.courier_log_in = LoginMethod.log_in_courier(gener_courier_data_login[1],gener_courier_data_login[2])

        assert self.courier_log_in.status_code == 200
        assert "id" in self.courier_log_in.json()

    @allure.title('Ошибка указав неправильный логин ')
    def test_incorrect_login(self, gener_courier_data_login):

        self.courier_log_in = LoginMethod.log_in_courier('pipq',gener_courier_data_login[2])

        assert self.courier_log_in.status_code == 404
        assert self.courier_log_in.json()["message"] == "Учетная запись не найдена"

    @allure.title('Ошибка указав неправильный пароль')
    def test_incorrect_password(self, gener_courier_data_login):

        self.courier_log_in = LoginMethod.log_in_courier(gener_courier_data_login[1],"1234")

        assert self.courier_log_in.status_code == 404
        assert self.courier_log_in.json()["message"] == "Учетная запись не найдена"  

    @allure.title('Ошибка не указав пароль в теле')
    def test_the_password_field_is_missing(self,gener_courier_data_login):

        self.courier_log_in = LoginMethod.log_in_courier(gener_courier_data_login[1],"")

        assert self.courier_log_in.status_code == 400
        assert self.courier_log_in.json()["message"] == "Недостаточно данных для входа"

    @allure.title('Усешная авторизация возвращает id')
    def test_successful_login_returns_id(self, gener_courier_data_login):

        self.courier_log_in = LoginMethod.log_in_courier(gener_courier_data_login[1],gener_courier_data_login[2])

        assert self.courier_log_in.status_code == 200
        assert "id" in self.courier_log_in.json()    









