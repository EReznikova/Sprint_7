import requests 
import random
import string
import allure
from new_user import generate_random_string
from data import (
    COURIER_ALREADY_EXISTS_MESSAGE,
    COURIER_MISSING_REQUIRED_DATA_MESSAGE,
)
from urls import COURIER_URL


class TestCourier:
    @allure.title("Тест создания курьера")
    def test_create_courier(self, courier_data):
        response = requests.post(COURIER_URL, data=courier_data, verify=False)
        assert 201 == response.status_code
        assert response.json() == {"ok": True}

    @allure.title("Тест дублирования создания курьера")
    def test_create_double_courier(self, courier_data):
        response = requests.post(COURIER_URL, data=courier_data, verify=False)
        response = requests.post(COURIER_URL, data=courier_data, verify=False)
        assert 409 == response.status_code
        assert  response.json()["message"] == COURIER_ALREADY_EXISTS_MESSAGE

    @allure.title("Тест обязательности поля логин при создани курьера")
    def test_create_courier_required_login(self):
        password = generate_random_string(10)
        first_name = generate_random_string(10)
        new_data = {
            "password": password,
            "firstName": first_name
        }
        response = requests.post(COURIER_URL, data=new_data, verify=False)
        assert 400 == response.status_code
        assert  response.json()["message"] == COURIER_MISSING_REQUIRED_DATA_MESSAGE

    @allure.title("Тест обязательности поля пароль при создани курьера")
    def test_create_courier_required_password(self):
        login = generate_random_string(10)
        first_name = generate_random_string(10)
        new_data1 = {
            "login": login,
            "firstName": first_name
        }
        response = requests.post(COURIER_URL, data=new_data1, verify=False)
        assert 400 == response.status_code
        assert  response.json()["message"] == COURIER_MISSING_REQUIRED_DATA_MESSAGE
