import requests
from urls import Urls


class UserAPI:
    @staticmethod
    def registration(email: str, password: str):
        response = requests.post(Urls.REGISTRATION, json={"email": email, "password": password, "submitPassword": password})
        return response

    @staticmethod
    def authentication(email: str, password: str):
        response = requests.post(Urls.AUTHENTICATION, json={"email": email, "password": password})
        return response
