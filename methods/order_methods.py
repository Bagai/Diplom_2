import requests
from data import BASE_URL
import allure
import json


class OrderMethods:

    def create_order(self, ingredient_ids=None, token=None):
        payload = {"ingredients": ingredient_ids}
        headers = {"Authorization": token}
        response = requests.post(f"{BASE_URL}/orders", data=payload, headers=headers)
        try:
            return response.status_code, response.json()
        except json.JSONDecodeError:
            return response.status_code, response.text

    def get_user_orders(self, token):
        headers = {"Authorization": token}
        response = requests.get(f"{BASE_URL}/orders", headers=headers)
        return response.status_code, response.json()

    def get_all_orders(self):
        response = requests.get(f"{BASE_URL}/orders/all")
        return response.status_code, response.json()
