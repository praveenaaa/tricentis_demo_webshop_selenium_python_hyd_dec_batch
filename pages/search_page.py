from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class SearchPage(BasePage):
    SEARCH_BOX = (By.NAME, "q")
    SEARCH_BTN = (By.XPATH, "//input[@value='Search']")
    FIRST_PRODUCT = (By.XPATH, "(//h2[@class='product-title']/a)[1]")

    def search_product(self, product):
        self.type(self.SEARCH_BOX, product)
        self.click(self.SEARCH_BTN)
        self.click(self.FIRST_PRODUCT)
