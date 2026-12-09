import pytest

from main import app


pytestmark = pytest.mark.unit


def test_app_registers_users_routes():
    paths = app.openapi()["paths"]

    assert "/api/users/" in paths
    assert "/api/users/{user_id}" in paths


def test_app_users_routes_methods():
    paths = app.openapi()["paths"]

    assert set(paths["/api/users/"]) == {"get", "post"}
    assert set(paths["/api/users/{user_id}"]) == {"get", "put", "delete"}


def test_app_has_cors_middleware():
    middlewares = [m.cls.__name__ for m in app.user_middleware]

    assert "CORSMiddleware" in middlewares
