import pytest
from selenium import webdriver
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

#Logout redirection
def test_logout_redirection(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    #Login
    driver.get("https://www.saucedemo.com/")
    login_page.login("standard_user", "secret_sauce")

    #Check if Logout button is accessible and click it
    inventory_page.logout()

    #Validation: Verify redirection to login screen
    assert driver.current_url == "https://www.saucedemo.com/"
    assert login_page.find_element(login_page.LOGIN_BUTTON).is_displayed()