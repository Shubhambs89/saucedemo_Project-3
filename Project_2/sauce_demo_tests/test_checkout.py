import pytest
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

# Test Case 8: Checkout and screenshot
def test_checkout_and_screenshot(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    #Login and navigate to Cart
    driver.get("https://www.saucedemo.com/")
    login_page.login("standard_user", "secret_sauce")
    inventory_page.add_random_products(2)  # Adding 2 is enough for the checkout test
    inventory_page.go_to_cart()

    #Start Checkout
    inventory_page.click_checkout()

    #Fill Checkout Form
    driver.find_element(By.ID, "first-name").send_keys("Automation")
    driver.find_element(By.ID, "last-name").send_keys("User")
    driver.find_element(By.ID, "postal-code").send_keys("12345")
    driver.find_element(By.ID, "continue").click()

    # 4. CAPTURE SCREENSHOT
    screenshot_path = "order_summary.png"
    driver.save_screenshot(screenshot_path)
    print(f"\nScreenshot saved to: {os.path.abspath(screenshot_path)}")

    #Validation
    assert "checkout-step-two.html" in driver.current_url
    assert driver.find_element(By.CLASS_NAME, "summary_total_label").is_displayed()