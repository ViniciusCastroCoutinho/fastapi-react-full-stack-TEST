from selenium.webdriver.common.by import By
from selenium.webdriver.remote.errorhandler import NoSuchElementException
from selenium.webdriver.support.wait import TimeoutException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pytest
import random, string

@pytest.mark.ui
def test_ui_edit_user(with_previous_user, driver):
    # CT08
    user = WebDriverWait(driver, 1).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "list-group-item"))
    )

    previous_name = user.find_element(By.XPATH, "//strong").text

    edit_button = user.find_element(By.XPATH, "//button[contains(text(), 'Edit')]")
    edit_button.click()

    name_input = driver.find_elements(By.CLASS_NAME, "form-control")[0]
    new_username = ''.join(random.choices(string.ascii_letters + string.digits, k=5))

    name_input.clear()
    name_input.send_keys(new_username)

    update_button = driver.find_element(By.CLASS_NAME, "btn-primary")
    update_button.click()

    try:
        WebDriverWait(user, 1).until(
            EC.text_to_be_present_in_element((By.TAG_NAME, "strong"), new_username)
        )
    except TimeoutException:
        raise AssertionError("Username wasn't updated")

    try:
        driver.find_element(By.XPATH, f"//strong[contains(text(), '{previous_name}')]")
        raise AssertionError("Old username was still present")
    except NoSuchElementException:
        pass