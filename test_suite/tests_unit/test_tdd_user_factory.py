"""
TDD - Funcionalidade 1: fábrica de dados de usuário para os testes.

Requisitos:
- make_user() devolve {"name", "email"} aceitos pela API (nome não vazio,
  e-mail em formato válido);
- chamadas sucessivas geram nomes e e-mails diferentes, para que os testes
  não colidam entre si;
- é possível fixar campos: make_user(name="Ana").
"""

import pytest

from models import UserCreate
from support.user_factory import make_user


pytestmark = pytest.mark.unit


def test_make_user_returns_name_and_email():
    user = make_user()

    assert set(user) == {"name", "email"}


def test_make_user_is_accepted_by_api_model():
    user = make_user()

    validated = UserCreate(**user)

    assert validated.name.strip() != ""
    assert validated.email == user["email"]


def test_make_user_generates_unique_data():
    users = [make_user() for _ in range(200)]

    assert len({u["name"] for u in users}) == 200
    assert len({u["email"] for u in users}) == 200


def test_make_user_allows_overriding_fields():
    user = make_user(name="Ana")

    assert user["name"] == "Ana"
    assert "@" in user["email"]
