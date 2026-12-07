import pytest
import requests
import random, string

"""Update User"""

@pytest.mark.api
def test_ct08(
        backend_url,
        with_previous_user
):
    # CT08
    name = ''.join(random.choices(string.ascii_letters + string.digits, k=5))
    email = ''.join(random.choices(string.ascii_letters + string.digits, k=5)) + "@gmail.com"
    user_id = with_previous_user

    response = requests.put(
        url=(backend_url + f"/api/users/{user_id}"),
        json={"name":name, "email":email}
    )
    assert response.status_code == 200
