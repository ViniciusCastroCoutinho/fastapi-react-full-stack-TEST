import pytest
import requests

@pytest.mark.api
def test_api_edit_user_error(
        backend_url,
):
    # CT07
    response = requests.get(
        url=(backend_url + f"/api/users/999")
    )

    assert response.status_code == 404, "Usuário com id 999 existe"

    assert not response.request.body, "Usuário com id 999 existe"