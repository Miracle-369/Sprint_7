import pytest
import requests

from generet import *
from login_method import LoginMethod
from delete_corier_method import DelCourierMethod
from create_courier_method import CreateCourier


@pytest.fixture
def gener_courier_data():
    
    gen_courier = generated_courier_body()

    login = gen_courier['login']
    password = gen_courier['password']
    name = gen_courier['firstName']
    
    yield [gen_courier, login, password, name]

    courier_id = LoginMethod.create_id(login, password)

    DelCourierMethod.delete_courier(courier_id)

@pytest.fixture
def gener_courier_data_not_login():
    
    gen_courier = generated_courier_body()
    
    login = gen_courier['login']
    password = gen_courier['password']
    name = gen_courier['firstName']

    courier_not_login = [password, name]

    yield [courier_not_login]

@pytest.fixture
def gener_courier_data_login():

    create_courier = generated_courier_body()
    CreateCourier.create_courier(create_courier)

    login = create_courier['login']
    password = create_courier['password']

    login_courier = [login, password]

    yield [login_courier,login,password]

    courier_id = LoginMethod.create_id(login, password)
    DelCourierMethod.delete_courier(courier_id)












