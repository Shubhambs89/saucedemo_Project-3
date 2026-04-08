import pytest
from selenium import webdriver

@pytest.fixture
def driver():
    driver = webdriver.Chrome()  # Ensure chromedriver is in PATH
    driver.maximize_window()
    yield driver
    driver.quit()

# Test-Case 4: cart button is visibility after login.
def test_cart_icon_visibility(driver):
    from pages.login_page import LoginPage
    from pages.inventory_page import InventoryPage

    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    driver.get("https://www.saucedemo.com/")
    login_page.login("standard_user", "secret_sauce")

    #Validation
    assert inventory_page.is_cart_visible(), "Cart icon was not visible after login!"