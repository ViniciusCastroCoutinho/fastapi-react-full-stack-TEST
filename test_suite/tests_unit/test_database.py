import importlib

import pytest

import database as db


pytestmark = pytest.mark.unit


@pytest.fixture(autouse=True)
def restore_database():
    yield
    importlib.reload(db)


def test_database_starts_empty():
    importlib.reload(db)

    assert db.users_db == {}


def test_database_counter_starts_at_one():
    importlib.reload(db)

    assert db.user_id_counter == 1


def test_database_is_a_dict_keyed_by_id():
    db.users_db[7] = {"id": 7, "name": "Ana", "email": "ana@email.com"}

    assert isinstance(db.users_db, dict)
    assert db.users_db[7]["name"] == "Ana"
