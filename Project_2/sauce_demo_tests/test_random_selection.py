import pytest
from selenium import webdriver
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from selenium.webdriver.common.by import By


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

# Test-Case 5, 6, & 7: Random Selection and Cart Verification.
def test_random_product_selection(driver):

    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    #Login
    driver.get("https://www.saucedemo.com/")
    login_page.login("standard_user", "secret_sauce")

    # TC-5: Add 4 random products
    added_count = inventory_page.add_random_products(4)

    # Verify the badge count matches
    assert inventory_page.get_cart_count() == str(added_count)

    #TC-6: Navigate to Cart
    inventory_page.go_to_cart()

    #TC-7: Verify 4 items are in the cart list
    cart_items = driver.find_elements(By.CLASS_NAME, "cart_item")
    assert len(cart_items) == 4, f"Expected 4 items in cart, but found {len(cart_items)}"