from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest
import time
import random, string

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

@pytest.fixture
def with_previous_user(driver):
    driver.get("http://localhost:5173/")

    name_widget = driver.find_elements(By.CLASS_NAME, "form-control")[0]
    email_widget = driver.find_elements(By.CLASS_NAME, "form-control")[1]
    create_button = driver.find_element(By.CLASS_NAME, "btn-primary")

    name = ''.join(random.choices(string.ascii_letters + string.digits, k=5))
    name_widget.click()
    name_widget.send_keys(name)

    email = ''.join(random.choices(string.ascii_letters + string.digits, k=5)) + "@gmail.com"
    email_widget.click()
    email_widget.send_keys(email)

    create_button.click()

    time.sleep(1)