import pytest
import requests
import allure

BASE_URL = "https://qa-scooter.education-services.ru/api/v1/orders"

def cancel_order(track):
    requests.put(
        f"{BASE_URL}/cancel",
        params={"track": track},
        verify=False,
    )


class TestOrders:
    @pytest.mark.parametrize("color", [["BLACK"], ["GRAY"], ["GRAY", "BLACK"]])
    @allure.title("Тест создания заказа с разным цветом")
    def test_create_order_with_color(self, color):
        new_order_data = {
            "firstName": "Заказчик",
            "lastName": "Заказов",
            "address": "Москва, Красная площадь",
            "metroStation": 4,
            "phone": "+79151234567",
            "rentTime": 14,
            "deliveryDate": "2027-12-12",
            "comment": "комментарий",
            "color": color,
        }
        response = requests.post(BASE_URL, json=new_order_data, verify=False)

        assert response.status_code == 201
        assert "track" in response.json()
        cancel_order(response.json()["track"])

    @allure.title("Тест создания заказа без цвета")
    def test_create_order_without_color(self):
        new_order_data = {
            "firstName": "Заказчик",
            "lastName": "Заказов",
            "address": "Москва, Красная площадь",
            "metroStation": 4,
            "phone": "+79151234567",
            "rentTime": 14,
            "deliveryDate": "2027-12-12",
            "comment": "комментарий",
        }
        response = requests.post(BASE_URL, json=new_order_data, verify=False)
        assert response.status_code == 201
        assert "track" in response.json()
        cancel_order(response.json()["track"])

    @allure.title("Тест запроса заказов")
    def test_order_list_returns_orders(self):
        response = requests.get(BASE_URL, verify=False)
        assert response.status_code == 200
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)
