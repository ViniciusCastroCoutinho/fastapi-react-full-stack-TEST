import pytest
import requests
import random, string
import json

@pytest.mark.api
def test_api_edit_user(
        backend_url,
        with_previous_user
):
    # CT08
    name = ''.join(random.choices(string.ascii_letters + string.digits, k=5))
    email = ''.join(random.choices(string.ascii_letters + string.digits, k=5)) + "@gmail.com"
    user_id = with_previous_user

    payload = {"name": name, "email": email}

    response = requests.put(
        url=(backend_url + f"/api/users/{user_id}"),
        json=payload
    )
    assert response.status_code == 200

    response_payload = json.loads(response.request.body)
    assert response_payload == payload, f"Response payload {response_payload} was different from {payload}"