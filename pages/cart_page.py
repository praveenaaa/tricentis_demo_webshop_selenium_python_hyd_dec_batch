from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CartPage(BasePage):
    CART_LINK = (By.ID, "topcartlink")
    TERMS = (By.ID, "termsofservice")
    CHECKOUT = (By.ID, "checkout")

    def go_to_cart_and_checkout(self):
        self.click(self.CART_LINK)
        self.click(self.TERMS)
        self.click(self.CHECKOUT)
