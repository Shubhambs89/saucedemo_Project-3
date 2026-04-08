import pytest
from selenium import webdriver
from pages.login_page import LoginPage


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

user_data = [
    ("standard_user", "success"),
    ("locked_out_user", "error"),
    ("problem_user", "success"),
    ("performance_glitch_user", "success"),
    ("error_user", "success"),
    ("visual_user", "success")
]

@pytest.mark.parametrize("username, outcome", user_data)
def test_predefined_users_login(driver, username, outcome):
    login_page = LoginPage(driver)
    driver.get("https://www.saucedemo.com/")

    login_page.login(username, "secret_sauce")
    if outcome == "success":
        assert "inventory.html" in driver.current_url, f"Login failed for valid user: {username}"
    else:
        error_text = login_page.get_error_text()
        assert "Epic sadface: Sorry, this user has been locked out." in error_text, \
            f"Expected locked out error for {username}, but got: {error_text}"

# Test-Case 4: Check whether the cart button is visible after login.
def test_cart_icon_visibility(driver):
    from pages.login_page import LoginPage
    from pages.inventory_page import InventoryPage

    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    driver.get("https://www.saucedemo.com/")
    login_page.login("standard_user", "secret_sauce")

    #Validation
    assert inventory_page.is_cart_visible(), "Cart icon was not visible after login!"