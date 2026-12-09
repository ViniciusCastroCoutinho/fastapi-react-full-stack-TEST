import pytest
from pydantic import ValidationError

from models import User, UserCreate


pytestmark = pytest.mark.unit


# ============================================================
# Classe UserCreate
# ============================================================

def test_user_create_valid():
    user = UserCreate(name="João", email="joao@email.com")

    assert user.name == "João"
    assert user.email == "joao@email.com"


def test_user_create_invalid_email():
    with pytest.raises(ValidationError) as exc_info:
        UserCreate(name="João", email="email-invalido")

    assert exc_info.value.errors()[0]["loc"] == ("email",)


def test_user_create_missing_field():
    with pytest.raises(ValidationError) as exc_info:
        UserCreate(name="João")

    assert exc_info.value.errors()[0]["type"] == "missing"


def test_user_create_has_no_id():
    user = UserCreate(name="João", email="joao@email.com")

    assert "id" not in user.model_dump()


# ============================================================
# Classe User
# ============================================================

def test_user_valid():
    user = User(id=1, name="Maria", email="maria@email.com")

    assert user.model_dump() == {
        "id": 1,
        "name": "Maria",
        "email": "maria@email.com"
    }


def test_user_inherits_user_create():
    assert issubclass(User, UserCreate)


def test_user_requires_id():
    with pytest.raises(ValidationError):
        User(name="Maria", email="maria@email.com")


def test_user_invalid_id_type():
    with pytest.raises(ValidationError):
        User(id="abc", name="Maria", email="maria@email.com")
