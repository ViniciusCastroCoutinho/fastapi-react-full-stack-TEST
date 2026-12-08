import pytest
from fastapi.testclient import TestClient

import database as db
from main import app


@pytest.fixture(autouse=True)
def reset_database():
    """
    Mantém o banco em memória isolado entre os testes in-process.
    """
    db.users_db.clear()
    db.user_id_counter = 1

    yield

    db.users_db.clear()
    db.user_id_counter = 1


@pytest.fixture
def client():
    """
    Cliente HTTP em memória do FastAPI,
    sem iniciar servidor externo.
    """
    return TestClient(app)