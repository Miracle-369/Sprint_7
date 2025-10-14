

class Urls:

    BASE_URL = 'https://qa-scooter.praktikum-services.ru'

    CREATED_COURIER = '/api/v1/courier'
    ID_COURIER = '/api/v1/courier/login'
    DELETE_COURIER = "/api/v1/courier/"
    CREATED_ORDER = "/api/v1/orders"
    GET_ORDER = "/api/v1/orders"

class DataForCourier:
    
    CREATE_COURIER = {
    
    "login": "ninja",
    "password": "1234",
    "firstName": "saske"
}
    
    LOGIN_COURIER = {
    
    "login": "ninja",
    "password": "1234"
}
    
class DataOrder:

    ORDER_COLORS = [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
]    
    

