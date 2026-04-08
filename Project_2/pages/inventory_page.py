import random
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage

class InventoryPage(BasePage):
    INVENTORY_ITEMS = (By.CLASS_NAME, "inventory_item")
    ADD_TO_CART_BTNS = (By.CSS_SELECTOR, ".btn_inventory")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_CONTAINER = (By.ID, "shopping_cart_container")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    BURGER_MENU_BTN = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")
    RESET_SIDEBAR_LINK = (By.ID, "reset_sidebar_link")

    def add_random_products(self, count=4):
        items = self.driver.find_elements(*self.ADD_TO_CART_BTNS)
        selected_indices = random.sample(range(len(items)), count)
        for index in selected_indices:
            items[index].click()
        return count

    def get_cart_count(self):
        return self.find_element(self.CART_BADGE).text

    def logout(self):
        #Click the Burger Menu
        self.click((By.ID, "react-burger-menu-btn"))
        #Logout locator
        logout_link_locator = (By.ID, "logout_sidebar_link")
        logout_element = self.wait.until(EC.visibility_of_element_located(logout_link_locator))
        logout_element.click()

    def is_cart_visible(self):
        return self.find_element(self.CART_CONTAINER).is_displayed()

    def go_to_cart(self):
        self.click(self.CART_CONTAINER)

    def click_checkout(self):
        self.click(self.CHECKOUT_BTN)

    def reset_app_state(self):
        menu_button = self.find_element(self.BURGER_MENU_BTN)
        menu_button.click()

        try:
            reset_btn = self.wait.until(EC.element_to_be_clickable(self.RESET_SIDEBAR_LINK))
            reset_btn.click()
        except TimeoutException:
            self.driver.refresh()
            self.click(self.BURGER_MENU_BTN)
            reset_btn = self.wait.until(EC.element_to_be_clickable(self.RESET_SIDEBAR_LINK))
            reset_btn.click()

    CHECKOUT_BTN = (By.ID, "checkout")
    RESET_SIDEBAR_LINK = (By.ID, "reset_sidebar_link")