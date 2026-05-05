import random
import string
import requests
import allure
from api.endpoints import *
from api.body_response import *

# Генерация рандомной строки
def generate_random_string(length):
        letters = string.ascii_lowercase
        return ''.join(random.choice(letters) for i in range(length))


# Генерация payload с: емайл, пароль, имя
def generate_payload_email_password_name():
    payload = {
    "email": f"{generate_random_string(10)}@gmail.com",
    "password": generate_random_string(10),
    "name": generate_random_string(10)
    }
    return payload


# payload для тестов
def build_user_payload(email, password, name):
    return {"email": email, "password": password, "name": name}


# Генерация payload с: пароль, имя 
def generate_payload_password_name():
    payload = {
    "password": generate_random_string(10),
    "name": generate_random_string(10)
    }
    return payload


# Генерация payload с: емейл, имя 
def generate_payload_email_name():
    payload = {
    "email": f"{generate_random_string(10)}@gmail.com",
    "name": generate_random_string(10)
    }
    return payload


# Генерация payload с: емейл, пароль 
def generate_payload_email_password():
    payload = {
    "email": f"{generate_random_string(10)}@gmail.com",
    "password": generate_random_string(10)
    }
    return payload


# Генерация емейл, пароль 
email_bad = f"{generate_random_string(10)}@gmail.com"
password_bad = generate_random_string(10)

@allure.step("Создаём дублирующего пользователя")
def duplicate_user(payload):
    return requests.post(REGISTER_USER, json=payload)


@allure.step("Зарегистрировать пользователя без емейла")   
def registering_a_new_user_without_a_email():   
    payload = generate_payload_password_name()  
    response = requests.post(REGISTER_USER, json=payload)
    return response


@allure.step("Зарегистрировать пользователя без пароля")   
def registering_a_new_user_without_a_password():   
    payload = generate_payload_email_name()  
    response = requests.post(REGISTER_USER, json=payload) 
    return response


@allure.step("Зарегистрировать пользователя без имени")   
def registering_a_new_user_without_a_name():   
    payload = generate_payload_email_password()  
    response = requests.post(REGISTER_USER, json=payload) 
    return response


@allure.step("Авторизовать пользователя с обязательными полями")
def user_authorization_with_required_fields(email, password):
    payload = {"email": email, "password": password,}
    response = requests.post(LOGIN_USER, json=payload)
    return response


@allure.step("Получить id ингредиентов")
def get_ingredient_ids():
    response = requests.get(GET_INGREDIENTS)
    ingredients = response.json()["data"]
    return [ingredients[0]["_id"], ingredients[1]["_id"]]


@allure.step("Создать заказ с ингредиентами")
def create_order(ingredients, access_token=None):
    payload = {"ingredients": ingredients}

    headers = None
    if access_token:
        headers = {"Authorization": access_token}

    response = requests.post(CREATE_ORDER, json=payload, headers=headers)
    return response


@allure.step("Создать заказ без ингредиентов")
def create_order_without_ingredients():
    payload = {"ingredients": []}

    response = requests.post(CREATE_ORDER, json=payload)
    return response


@allure.step("Создать заказ с неверным хэш ингредиентов")
def create_order_with_invalid_ingredient_hash():
    payload = {"ingredients": ["60d3b41abdacab0026a733c"]}

    response = requests.post(CREATE_ORDER, json=payload)
    return response
