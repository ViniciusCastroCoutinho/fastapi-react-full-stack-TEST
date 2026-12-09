"""Cliente HTTP da API de usuários (/api/users/) para os testes automatizados."""

import requests


class UsersApi:
    def __init__(self, base_url):
        self.collection_url = base_url.rstrip("/") + "/api/users/"

    def _item_url(self, user_id):
        return f"{self.collection_url}{user_id}"

    def list(self):
        return requests.get(self.collection_url)

    def get(self, user_id):
        return requests.get(self._item_url(user_id))

    def create(self, payload):
        return requests.post(self.collection_url, json=payload)

    def update(self, user_id, payload):
        return requests.put(self._item_url(user_id), json=payload)

    def delete(self, user_id):
        return requests.delete(self._item_url(user_id))

    def delete_all(self):
        for user in self.list().json():
            self.delete(user["id"])
