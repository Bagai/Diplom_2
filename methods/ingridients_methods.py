import requests
from data import BASE_URL
import allure


class IngredientsMethods:
    def get_ingredients(self):
        response = requests.get(f"{BASE_URL}/ingredients")
        return response.status_code, response.json()


