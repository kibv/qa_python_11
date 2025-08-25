import requests
from urls import Urls


class ListingAPI:
    @staticmethod
    def create(token, data, files):
        headers = {
            "Authorization": f"Bearer {token}",
            "Accept": "application/json"
        }
        response = requests.post(Urls.CREATE, headers=headers, data=data, files=files)
        return response

    @staticmethod
    def update(token, data, files, listing_id):
        headers = {
            "Authorization": f"Bearer {token}",
            "Accept": "application/json"
        }
        response = requests.patch(f'{Urls.UPDATE}{listing_id}', headers=headers, data=data, files=files)

        return response

    @staticmethod
    def delete(token, listing_id):
        headers = {
            "Authorization": f"Bearer {token}",
            "Accept": "application/json"
        }
        response = requests.delete(f'{Urls.DELETE}{listing_id}', headers=headers)

        return response
