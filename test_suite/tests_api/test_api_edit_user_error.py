import pytest
import requests
import random, string

@pytest.mark.api
def test_api_edit_user_error(
        backend_url,
        with_previous_user
):
    # CT09
    name = ''.join(random.choices(string.ascii_letters + string.digits, k=5))
    email = ''.join(random.choices(string.ascii_letters + string.digits, k=5)) + "@gmail.com"

    payload = {"name": name, "email": email}

    response = requests.put(
        url=(backend_url + f"/api/users/999"),
        json=payload
    )
    assert response.status_code == 404