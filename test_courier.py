import requests 
import random
import string
from new_user import delete_user

def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

BASE_URL = 'https://qa-scooter.education-services.ru/api/v1/courier'

class TestCourier:
    def test_create_courier(self):
        login = generate_random_string(10)
        password = generate_random_string(10)
        first_name = generate_random_string(10)
        new_data = {
            "login": login,
            "password": password,
            "firstName": first_name
        }
        response = requests.post(BASE_URL, data=new_data, verify=False)
        assert 201 == response.status_code
        assert response.json() == {"ok": True}
        delete_user({"login": login,"password": password})


    def test_create_double_courier(self):
        login = generate_random_string(10)
        password = generate_random_string(10)
        first_name = generate_random_string(10)
        new_data = {
            "login": login,
            "password": password,
            "firstName": first_name
        }
        response = requests.post(BASE_URL, data=new_data, verify=False)
        response = requests.post(BASE_URL, data=new_data, verify=False)
        assert 409 == response.status_code
        assert  response.json()["message"] == "Этот логин уже используется. Попробуйте другой."
        delete_user({"login": login,"password": password})

    def test_create_courier_required_fields(self):
        login = generate_random_string(10)
        password = generate_random_string(10)
        first_name = generate_random_string(10)
        new_data = {
            "password": password,
            "firstName": first_name
        }
        response = requests.post(BASE_URL, data=new_data, verify=False)
        assert 400 == response.status_code
        assert  response.json()["message"] == "Недостаточно данных для создания учетной записи"
        new_data1 = {
            "login": login,
            "firstName": first_name
        }
        response = requests.post(BASE_URL, data=new_data1, verify=False)
        assert 400 == response.status_code
        assert  response.json()["message"] == "Недостаточно данных для создания учетной записи"