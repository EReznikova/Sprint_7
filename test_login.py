import requests 
import allure
from new_user import generate_random_string
from data import (
    ACCOUNT_NOT_FOUND_MESSAGE,
    LOGIN_MISSING_REQUIRED_DATA_MESSAGE,
)
from urls import COURIER_LOGIN_URL


class TestLogin:
    @allure.title("Тест логина")
    def test_login(self, registered_courier):
        login_data = {
            "login": registered_courier["login"],
            "password": registered_courier["password"]
        }
        response = requests.post(COURIER_LOGIN_URL, data=login_data, verify=False)
        assert 200 == response.status_code
        id = response.json()["id"]
        assert id != ''

    @allure.title("Тест обязательности поля логин")
    def test_login_required_login(self):
        password = generate_random_string(10)
        login_data = {
            "password": password
        }
        response = requests.post(COURIER_LOGIN_URL, data=login_data, verify=False)
        assert 400 == response.status_code
        assert response.json()["message"] == LOGIN_MISSING_REQUIRED_DATA_MESSAGE

    @allure.title("Тест обязательности поля пароль")
    def test_login_required_password(self):
        login = generate_random_string(10)
        login_data = {
            "login": login
        }
        response = requests.post(COURIER_LOGIN_URL, data=login_data, verify=False)
        assert 400 == response.status_code
        assert response.json()["message"] == LOGIN_MISSING_REQUIRED_DATA_MESSAGE

    @allure.title("Тест ошибочный ввод логина")
    def test_wrong_login(self, registered_courier):
        login_data = {
            "login": '111',
            "password": registered_courier["password"]
        }
        response = requests.post(COURIER_LOGIN_URL, data=login_data, verify=False)
        assert 404 == response.status_code
        assert response.json()["message"] == ACCOUNT_NOT_FOUND_MESSAGE

    @allure.title("Тест ошибочный ввод пароля")
    def test_wrong_password(self, registered_courier):
        login_data = {
            "login": registered_courier["login"],
            "password": '111'
        }
        response = requests.post(COURIER_LOGIN_URL, data=login_data, verify=False)
        assert 404 == response.status_code
        assert response.json()["message"] == ACCOUNT_NOT_FOUND_MESSAGE
