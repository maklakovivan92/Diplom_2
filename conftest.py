import pytest
import requests
import allure
from api.endpoints import *
from helpers import *
from api.body_response import *

# Создание и удаление после теста уникального пользователя
@pytest.fixture
def new_user():
    with allure.step("Создать пользователя"):
        payload = generate_payload_email_password_name()
        create_response = requests.post(REGISTER_USER, json=payload)

        email = payload["email"]
        password = payload["password"]
        name = payload["name"]

        access_token = None
        if create_response.status_code == user_creation_success_code:
            access_token = create_response.json().get("accessToken")

    yield create_response, email, password, name, access_token

    with allure.step("Удалить пользователя"):
        
        if access_token:
            headers = {"Authorization": access_token}
            requests.delete(DELETE_USER, headers=headers)
            