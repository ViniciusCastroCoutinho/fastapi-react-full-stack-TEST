from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support.wait import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
import pytest

@pytest.mark.ui
def test_ui_delete_user(with_previous_user, driver):
    # CT21
    user = WebDriverWait(driver, 1).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "list-group-item"))
    )

    username = user.find_element(By.XPATH, "//strong").text

    delete_button = user.find_element(By.XPATH, "//button[contains(text(), 'Delete')]")
    delete_button.click()

    try:
        WebDriverWait(driver, 1).until(
            EC.invisibility_of_element_located((By.XPATH, f"//strong[contains(text(), '{username}')]"))
        )
    except TimeoutException:
        raise AssertionError("Old username was still present")