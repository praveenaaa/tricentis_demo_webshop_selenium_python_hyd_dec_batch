from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    LOGIN_LINK = (By.CLASS_NAME, "ico-login")
    EMAIL = (By.NAME, "Email")
    PASSWORD = (By.NAME, "Password")
    LOGIN_BTN = (By.XPATH, "//input[@value='Log in']")

    def login(self, email, password):
        self.click(self.LOGIN_LINK)
        self.type(self.EMAIL, email)
        self.type(self.PASSWORD, password)
        self.click(self.LOGIN_BTN)
