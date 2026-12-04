import requests 
import allure
from new_user import generate_random_string

BASE_URL = 'https://qa-scooter.education-services.ru/api/v1/courier/login'

class TestLogin:
    @allure.title("Тест логина")
    def test_login(self, registered_courier):
        login_data = {
            "login": registered_courier["login"],
            "password": registered_courier["password"]
        }
        response = requests.post(BASE_URL, data=login_data, verify=False)
        assert 200 == response.status_code
        id = response.json()["id"]
        assert id != ''

    @allure.title("Тест обязательности поля логин")
    def test_login_required_login(self):
        password = generate_random_string(10)
        login_data = {
            "password": password
        }
        response = requests.post(BASE_URL, data=login_data, verify=False)
        assert 400 == response.status_code
        assert response.json()["message"] == "Недостаточно данных для входа"

    @allure.title("Тест обязательности поля пароль")
    def test_login_required_password(self):
        login = generate_random_string(10)
        login_data = {
            "login": login
        }
        response = requests.post(BASE_URL, data=login_data, verify=False)
        assert 400 == response.status_code
        assert response.json()["message"] == "Недостаточно данных для входа"

    @allure.title("Тест ошибочный ввод логина")
    def test_wrong_login(self, registered_courier):
        login_data = {
            "login": '111',
            "password": registered_courier["password"]
        }
        response = requests.post(BASE_URL, data=login_data, verify=False)
        assert 404 == response.status_code
        assert response.json()["message"] == "Учетная запись не найдена"

    @allure.title("Тест ошибочный ввод пароля")
    def test_wrong_password(self, registered_courier):
        login_data = {
            "login": registered_courier["login"],
            "password": '111'
        }
        response = requests.post(BASE_URL, data=login_data, verify=False)
        assert 404 == response.status_code
        assert response.json()["message"] == "Учетная запись не найдена"
