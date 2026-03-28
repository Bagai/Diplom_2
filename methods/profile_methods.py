import requests
from data import BASE_URL
import allure

# from helpers import clear_token
import json


class ProfileMethods:

    def create_user(self, user_data):
        response = requests.post(f"{BASE_URL}/auth/register", data=user_data)
        return response.status_code, response.json()

    def login_user(self, email=None, password=None):
        payload = {"email": email, "password": password}
        response = requests.post(f"{BASE_URL}/auth/login", data=payload)
        return response.status_code, response.json()

    def logout_user(self, refresh_token=None):
        payload = {"token": refresh_token}
        response = requests.post(f"{BASE_URL}/auth/logout", data=payload)
        print(response)
        return response.status_code, response.json()

    def refresh_token(self, email, password):
        payload = {"email": email, "password": password}

        response = requests.post(f"{BASE_URL}/auth/token", data=payload)
        return response.status_code, response.json()

    def reset_password_request(self, email):
        payload = {"email": email}
        response = requests.post(f"{BASE_URL}/auth/password-reset", data=payload)
        return response.status_code, response.json()

    def reset_password(self, password, token):
        payload = {"password": password, "token": token}
        response = requests.post(f"{BASE_URL}/auth/password-reset", data=payload)
        return response.status_code, response.json()

    def get_user_info(self, token):
        headers = {"Authorization": token}
        response = requests.get(f"{BASE_URL}/auth/user", headers=headers)
        return response.status_code, response.json()

    def update_user_info(self, token=None, email=None, name=None, password=None):
        headers = {"Authorization": token}
        payload = {}
        if email:
            payload["email"] = email
        if name:
            payload["name"] = name
        if password:
            payload["password"] = password
        response = requests.patch(
            f"{BASE_URL}/auth/user", data=payload, headers=headers
        )
        return response.status_code, response.json()

    def delete_user(self, token):
        headers = {"Authorization": token}
        response = requests.delete(f"{BASE_URL}/auth/user", headers=headers)
        return response.status_code, response.json()
