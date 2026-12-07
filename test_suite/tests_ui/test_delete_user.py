import time
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.errorhandler import NoSuchElementException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest
import random, string

@pytest.mark.ui
def test_delete_user(driver, with_previous_user):
    user = WebDriverWait(driver, 1).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "list-group-item"))
    )

    username = user.find_element(By.XPATH, "//strong").text

    delete_button = user.find_element(By.XPATH, "//button[contains(text(), 'Delete')]")
    delete_button.click()

    time.sleep(1)

    try:
        driver.find_element(By.XPATH, f"//strong[contains(text(), '{username}')]")
        raise AssertionError("Old username was still present")
    except NoSuchElementException:
        pass