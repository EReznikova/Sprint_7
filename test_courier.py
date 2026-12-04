import requests 
import random
import string
import allure
from new_user import generate_random_string

BASE_URL = 'https://qa-scooter.education-services.ru/api/v1/courier'

class TestCourier:
    @allure.title("Тест создания курьера")
    def test_create_courier(self, courier_data):
        response = requests.post(BASE_URL, data=courier_data, verify=False)
        assert 201 == response.status_code
        assert response.json() == {"ok": True}

    @allure.title("Тест дублирования создания курьера")
    def test_create_double_courier(self, courier_data):
        response = requests.post(BASE_URL, data=courier_data, verify=False)
        response = requests.post(BASE_URL, data=courier_data, verify=False)
        assert 409 == response.status_code
        assert  response.json()["message"] == "Этот логин уже используется. Попробуйте другой."

    @allure.title("Тест обязательности поля логин при создани курьера")
    def test_create_courier_required_login(self):
        password = generate_random_string(10)
        first_name = generate_random_string(10)
        new_data = {
            "password": password,
            "firstName": first_name
        }
        response = requests.post(BASE_URL, data=new_data, verify=False)
        assert 400 == response.status_code
        assert  response.json()["message"] == "Недостаточно данных для создания учетной записи"

    @allure.title("Тест обязательности поля пароль при создани курьера")
    def test_create_courier_required_password(self):
        login = generate_random_string(10)
        first_name = generate_random_string(10)
        new_data1 = {
            "login": login,
            "firstName": first_name
        }
        response = requests.post(BASE_URL, data=new_data1, verify=False)
        assert 400 == response.status_code
        assert  response.json()["message"] == "Недостаточно данных для создания учетной записи"
