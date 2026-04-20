import allure
from api.body_response import *
from conftest import *


class TestCreatingAUser:

    @allure.title("Успешное создание уникального пользователя")
    def test_create_unique_user_success(self, new_user):
        create_response, email, password, name, access_token = new_user

        response_body = create_response.json()

        assert create_response.status_code == user_creation_success_code
        assert response_body["success"] is True
        assert response_body["user"]["email"] == email
        assert response_body["user"]["name"] == name
        assert "accessToken" in response_body
        assert "refreshToken" in response_body


    @allure.title("Нельзя создать двух одинаковых пользователей")
    def test_cannot_create_duplicate_user(self, new_user):
        create_response, email, password, name, access_token = new_user
        
        payload = build_user_payload(email, password, name)
        duplicate_response = duplicate_user(payload)

        assert duplicate_response.status_code == registered_user_creation_code
        assert duplicate_response.json() == registered_user_creation_response_body


    @allure.title("Нельзя создать пользователя без емейла")
    def test_create_without_a_email(self):
        response = (registering_a_new_user_without_a_email())

        assert response.status_code == user_creation_code_without_a_required_field
        assert response.json() == user_creation_response_body_without_required_field


    @allure.title("Нельзя создать пользователя без пароля")
    def test_create_without_a_password(self):
        response = (registering_a_new_user_without_a_password())

        assert response.status_code == user_creation_code_without_a_required_field
        assert response.json() == user_creation_response_body_without_required_field


    @allure.title("Нельзя создать пользователя без имени")
    def test_create_without_a_name(self):
        response = (registering_a_new_user_without_a_name())

        assert response.status_code == user_creation_code_without_a_required_field
        assert response.json() == user_creation_response_body_without_required_field
