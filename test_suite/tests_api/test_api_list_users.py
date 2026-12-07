import pytest
import requests
import random, string

NUM_USERS = 3

name_email_tuples = [
    (
        ''.join(random.choices(string.ascii_letters + string.digits, k=5)),
        ''.join(random.choices(string.ascii_letters + string.digits, k=5)) + "@gmail.com"
    ) for _ in range(NUM_USERS)
]

@pytest.mark.api
@pytest.mark.parametrize(
    "with_previous_users", [name_email_tuples], indirect=True
)
def test_api_list_users(
    backend_url,
    with_previous_users
):
    # CT05
    response = requests.get(
        url=(backend_url + f"/api/users")
    )

    assert response.status_code == 200, "Failed to get users"

    users = response.json()
    user_tuples = [(user.get("name"), user.get("email")) for user in users]

    for name_email_tuple in name_email_tuples:
        assert name_email_tuple in user_tuples,\
            f"User {name_email_tuple[0]} with email {name_email_tuple[1]} was not found."
