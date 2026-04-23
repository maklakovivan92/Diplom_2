import allure

from api.body_response import *
from conftest import *
from helpers import *


class TestCreateOrder:

    
    @allure.title("Можно создать заказ с авторизацией")
    def test_create_order_with_authorization(self, new_user):
        create_response, email, password, name, access_token = new_user

        ingredient_ids = get_ingredient_ids()
        response = create_order(ingredient_ids, access_token)

        response_body = response.json()

        assert response.status_code == successful_user_authorization_code
        assert response_body["success"] is True
        assert "order" in response_body


    @allure.title("Можно создать заказ без авторизации")
    def test_create_order_without_authorization(self):
        ingredient_ids = get_ingredient_ids()
        response = create_order(ingredient_ids)

        response_body = response.json()

        assert response.status_code == code_for_creating_an_order_without_authorization
        assert response_body["success"] is True
        assert "order" in response_body

    
    @allure.title("Можно создать заказ с ингредиентами")
    def test_create_order_with_ingredients(self):
        ingredient_ids = get_ingredient_ids()
        response = create_order(ingredient_ids)

        response_body = response.json()

        assert response.status_code == code_for_creating_an_order_with_ingredients
        assert response_body["success"] is True
        assert "order" in response_body
        assert "name" in response_body
        assert "number" in response_body["order"]


    @allure.title("Нельзя создать заказ без ингредиентов")
    def test_create_an_order_without_ingredients(self):
        response = create_order_without_ingredients()

        assert response.status_code == code_for_creating_an_order_without_ingredients
        assert response.json() == order_creation_response_body_without_ingredients


    @allure.title("Нельзя создать заказ с неверным хешем ингредиента")
    def test_create_order_with_invalid_ingredient_hash(self):
        response = create_order_with_invalid_ingredient_hash()

        assert response.status_code == order_creation_code_with_invalid_ingredient_hash
        