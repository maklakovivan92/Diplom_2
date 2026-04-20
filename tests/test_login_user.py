import allure
from api.body_response import *
from conftest import *
from helpers import *


class TestUserAuthorization:

    @allure.title("Пользователь может авторизоваться")
    def test_user_authorization(self, new_user):
        create_response, email, password, name, access_token = new_user
        authorization_response = user_authorization_with_required_fields(email, password)

        response_body = authorization_response.json()

        assert authorization_response.status_code == successful_user_authorization_code
        assert response_body["success"] is True
        assert response_body["user"]["email"] == email
        assert response_body["user"]["name"] == name
        assert "accessToken" in response_body
        assert "refreshToken" in response_body


    @allure.title("Пользователь не может авторизоваться с неправильным емейл")
    def test_user_authorization_with_a_bad_email(self, new_user):
        create_response, email, password, name, access_token = new_user
        authorization_response = user_authorization_with_required_fields(email_bad, password)

        assert authorization_response.status_code == Login_code_with_incorrect_username_and_password
        assert authorization_response.json() == login_response_body_with_invalid_login_and_password
    

    @allure.title("Пользователь не может авторизоваться с неправильным паролем")
    def test_user_authorization_with_a_bad_password(self, new_user):
        create_response, email, password, name, access_token = new_user
        authorization_response = user_authorization_with_required_fields(email, password_bad)

        assert authorization_response.status_code == Login_code_with_incorrect_username_and_password
        assert authorization_response.json() == login_response_body_with_invalid_login_and_password
