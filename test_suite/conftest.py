from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.errorhandler import NoSuchElementException
import pytest
import random, string
import os
import requests

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get(os.environ.get("FRONTEND_URL"))
    yield driver
    driver.quit()

@pytest.fixture
def with_previous_user():
    # find out whether there are users or not
    backend_url = os.environ.get("BACKEND_URL")
    response = requests.get(
        url=backend_url + "/api/users/",
    )

    if not response.json():
        # create a user
        name = ''.join(random.choices(string.ascii_letters + string.digits, k=5))
        email = ''.join(random.choices(string.ascii_letters + string.digits, k=5)) + "@gmail.com"

        response = requests.post(
            url=backend_url + "/api/users/",
            json={"name": name, "email": email}
        )
        # returns id of created user
        return response.json().get("id")
    else:
        # returns id of first user
        return response.json()[0].get("id")

@pytest.fixture
def with_previous_users(request):
    name_email_tuples = request.param

    for name_email_tuple in name_email_tuples:
        name = name_email_tuple[0]
        email = name_email_tuple[1]

        requests.post(
            url=os.environ.get("BACKEND_URL") + "/api/users/",
            json={"name": name, "email": email}
        )

@pytest.fixture
def without_users():
    backend_url = os.environ.get("BACKEND_URL")
    response = requests.get(
        url=backend_url + "/api/users/",
    )

    for user in response.json():
        requests.delete(
            url=backend_url + f"/api/users/{user.get("id")}",
        )

@pytest.fixture
def backend_url():
    return os.environ.get("BACKEND_URL")