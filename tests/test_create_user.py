import allure
from api.body_response import *
from conftest import *
from helpers import *


class TestCreatingAUser:

    @allure.title("Успешное создание уникального пользователя")
    def test_create_unique_user_success(self):
        payload = generate_payload_email_password_name()
        response = requests.post(REGISTER_USER, json=payload)

        response_body = response.json()

        assert response.status_code == user_creation_success_code
        assert response_body["success"] is True
        assert response_body["user"]["email"] == payload["email"]
        assert response_body["user"]["name"] == payload["name"]
        assert "accessToken" in response_body
        assert "refreshToken" in response_body

        access_token = response_body.get("accessToken")

        if access_token:
            headers = {"Authorization": access_token}
            requests.delete(DELETE_USER, headers=headers)


    @allure.title("Нельзя создать двух одинаковых пользователей")
    def test_cannot_create_duplicate_user(self, new_user):
        create_response, email, password, name, access_token = new_user
        
        payload = build_user_payload(email, password, name)
        duplicate_response = duplicate_user(payload)

        assert duplicate_response.status_code == registered_user_creation_code
        assert duplicate_response.json() == registered_user_creation_response_body


    @pytest.mark.parametrize(
        "missing_field",
        ["email", "password", "name"],
        ids=["without_email", "without_password", "without_name"]
    )
    def test_create_user_without_required_field(self, missing_field):
        payload = generate_payload_email_password_name()
        payload.pop(missing_field)

        response = requests.post(REGISTER_USER, json=payload)

        assert response.status_code == user_creation_code_without_a_required_field
        assert response.json() == user_creation_response_body_without_required_field
