import pytest
from  selenium import webdriver
from pages.login_page import LoginPage

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

#Test-Case 2: Login with invalid credentials.
def test_invalid_login_credentials(driver):
    login_page = LoginPage(driver)
    driver.get("https://www.saucedemo.com/")

    login_page.login("Standard_user", "group")

    assert "inventory.html" not in driver.current_url

    actual_error = login_page.get_error_message()
    expected_error = "Username and password do not match any user in this service"

    assert expected_error in actual_error, f"Expected error '{expected_error}' not found"