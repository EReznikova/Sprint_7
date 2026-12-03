import requests 
from new_user import register_new_courier_and_return_login_password
from new_user import delete_user

BASE_URL = 'https://qa-scooter.education-services.ru/api/v1/courier/login'

class TestLogin:
    def test_login(self):
        login = register_new_courier_and_return_login_password()
        login_data = {
            "login": login[0],
            "password": login[1]
        }
        response = requests.post(BASE_URL, data=login_data, verify=False)
        assert 200 == response.status_code
        id = response.json()["id"]
        assert id != ''
        delete_user(login_data)


    def test_login_required_fields(self):
        login = register_new_courier_and_return_login_password()
        login_data = {
            "password": login[1]
        }
        response = requests.post(BASE_URL, data=login_data, verify=False)
        assert 400 == response.status_code
        assert response.json()["message"] == "Недостаточно данных для входа"
        login_data = {
            "login": login[0]
        }
        response = requests.post(BASE_URL, data=login_data, verify=False)
        assert 400 == response.status_code
        assert response.json()["message"] == "Недостаточно данных для входа"
        delete_user({"login": login[0],"password": login[1]})

    
    def test_wrong_login(self):
        login = register_new_courier_and_return_login_password()
        login_data = {
            "login": '111',
            "password": login[1]
        }
        response = requests.post(BASE_URL, data=login_data, verify=False)
        assert 404 == response.status_code
        assert response.json()["message"] == "Учетная запись не найдена"
        delete_user({"login": login[0],"password": login[1]})

    def test_wrong_password(self):
        login = register_new_courier_and_return_login_password()
        login_data = {
            "login": login[0],
            "password": '111'
        }
        response = requests.post(BASE_URL, data=login_data, verify=False)
        assert 404 == response.status_code
        assert response.json()["message"] == "Учетная запись не найдена"
        delete_user({"login": login[0],"password": login[1]})
