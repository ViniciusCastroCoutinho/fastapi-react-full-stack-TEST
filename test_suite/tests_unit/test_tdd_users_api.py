"""
TDD - Funcionalidade 2: cliente HTTP da API de usuários para os testes.

Requisitos:
- UsersApi(base_url) monta as URLs de /api/users/ sem barra duplicada;
- list/get/create/update/delete usam o método HTTP correto e devolvem
  a resposta do requests;
- delete_all() remove todos os usuários listados.

O módulo requests é substituído por um mock (unittest.mock), então
estes testes não precisam do backend rodando.
"""

from unittest.mock import MagicMock, call, patch

import pytest

from support.users_api import UsersApi


pytestmark = pytest.mark.unit

BASE = "http://api.test"


@pytest.fixture
def http():
    with patch("support.users_api.requests") as mock_requests:
        yield mock_requests


def test_base_url_trailing_slash_is_normalized(http):
    UsersApi(BASE + "/").list()

    http.get.assert_called_once_with(f"{BASE}/api/users/")


def test_list_uses_get(http):
    response = UsersApi(BASE).list()

    http.get.assert_called_once_with(f"{BASE}/api/users/")
    assert response is http.get.return_value


def test_get_uses_user_url(http):
    UsersApi(BASE).get(7)

    http.get.assert_called_once_with(f"{BASE}/api/users/7")


def test_create_posts_json(http):
    payload = {"name": "Ana", "email": "ana@example.com"}

    response = UsersApi(BASE).create(payload)

    http.post.assert_called_once_with(f"{BASE}/api/users/", json=payload)
    assert response is http.post.return_value


def test_update_puts_json(http):
    payload = {"name": "Ana", "email": "ana@example.com"}

    UsersApi(BASE).update(3, payload)

    http.put.assert_called_once_with(f"{BASE}/api/users/3", json=payload)


def test_delete_uses_delete(http):
    UsersApi(BASE).delete(3)

    http.delete.assert_called_once_with(f"{BASE}/api/users/3")


def test_delete_all_removes_every_listed_user(http):
    listed = MagicMock()
    listed.json.return_value = [{"id": 1}, {"id": 2}]
    http.get.return_value = listed

    UsersApi(BASE).delete_all()

    assert http.delete.call_args_list == [
        call(f"{BASE}/api/users/1"),
        call(f"{BASE}/api/users/2"),
    ]
