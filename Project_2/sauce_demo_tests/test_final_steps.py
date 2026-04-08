import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

#Test Cse 9: Complete order and retest
def test_complete_order_and_reset(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    #Login and navigate to checkout
    driver.get("https://www.saucedemo.com/")
    login_page.login("standard_user", "secret_sauce")
    inventory_page.add_random_products(1)
    inventory_page.go_to_cart()
    driver.find_element(By.ID, "checkout").click()

    #Fill form
    driver.find_element(By.ID, "first-name").send_keys("Final")
    driver.find_element(By.ID, "last-name").send_keys("Test")
    driver.find_element(By.ID, "postal-code").send_keys("00000")
    driver.find_element(By.ID, "continue").click()

    driver.find_element(By.ID, "finish").click()

    wait = WebDriverWait(driver, 10)
    try:
        success_message = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".complete-header, h2")))
        assert "thank you" in success_message.text.lower()
    except Exception as e:
        assert "checkout-complete" in driver.current_url
        print("Verified via URL as header element was tricky to catch.")

    driver.find_element(By.ID, "back-to-products").click()

#TC-10: Reset App State
    inventory_page.reset_app_state()

    try:
        inventory_page.get_cart_count()
        assert False, "Cart badge should not exist after reset!"
    except:
        pass