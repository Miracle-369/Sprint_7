
from faker import Faker

fake = Faker()

def generated_courier_body():
    
    return {
    
    "login": fake.name(),
    "password": fake.password(6),
    "firstName": fake.first_name()
}

def generated_order_body():
    
    return {
    
    "firstName": "Naruto",
    "lastName": "Uchiha",
    "address": "Konoha, 142 apt.",
    "metroStation": 4,
    "phone": "+7 800 355 35 35",
    "rentTime": 5,
    "deliveryDate": "2020-06-06",
    "comment": "Saske, come back to Konoha",
    "color": [
        "BLACK"
    ]
}
    