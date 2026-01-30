from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class ProductPage(BasePage):
    ADD_TO_CART = (By.CSS_SELECTOR, "input[id^='add-to-cart-button']")
    CLOSE_BAR = (By.CLASS_NAME, "close")

    def add_to_cart(self):
        self.click(self.ADD_TO_CART)
        try:
            self.click(self.CLOSE_BAR)
        except:
            pass
