import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import TimeoutException
import pytest
import random, string
import os

@pytest.mark.ui
def test_ui_register_user(driver):
    # CT01
    driver.get(os.environ.get("FRONTEND_URL"))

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

    try:
        WebDriverWait(driver, 1).until(
            EC.visibility_of_element_located((By.XPATH, f"//strong[contains(text(), '{name}')]"))
        )
    except TimeoutException:
        raise AssertionError(f"Could not find user {name}")