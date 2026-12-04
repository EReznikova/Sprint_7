import pytest
import requests

from new_user import delete_user, generate_random_string


COURIER_URL = "https://qa-scooter.education-services.ru/api/v1/courier"


@pytest.fixture
def courier_data():
    """Возвращает данные нового курьера и удаляет его после теста."""
    courier = {
        "login": generate_random_string(10),
        "password": generate_random_string(10),
        "firstName": generate_random_string(10),
    }

    yield courier

    delete_user(courier)


@pytest.fixture
def registered_courier(courier_data):
    """Создаёт курьера перед тестом; удаление выполняет courier_data."""
    response = requests.post(COURIER_URL, data=courier_data, verify=False)
    assert response.status_code == 201

    return courier_data
