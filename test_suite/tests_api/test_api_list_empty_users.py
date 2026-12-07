import pytest
import requests
import random, string

@pytest.mark.api
def test_api_list_empy_users(
    backend_url,
    without_users
):
    # CT06
    response = requests.get(
        url=(backend_url + f"/api/users")
    )

    assert response.status_code == 200, "Failed to get users"

    assert not response.json(), "User list was NOT empty"
