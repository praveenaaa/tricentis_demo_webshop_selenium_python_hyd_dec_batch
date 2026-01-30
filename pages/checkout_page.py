from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CheckoutPage(BasePage):
    BILLING_DD = (By.NAME, "billing_address_id")
    SHIPPING_DD = (By.NAME, "shipping_address_id")
    BILLING_CONTINUE = (By.CSS_SELECTOR, "#billing-buttons-container input")
    SHIPPING_CONTINUE = (By.CSS_SELECTOR, "#shipping-buttons-container input")
    SHIPPING_METHOD_CONTINUE = (By.CSS_SELECTOR, ".shipping-method-next-step-button")
    PAYMENT_METHOD_CONTINUE = (By.CSS_SELECTOR, ".payment-method-next-step-button")
    PAYMENT_INFO_CONTINUE = (By.CSS_SELECTOR, ".payment-info-next-step-button")
    SHIPPING_METHOD = (By.ID, "shippingoption_1")
    PAYMENT_METHOD = (By.XPATH, "//input[@value='Payments.CheckMoneyOrder']")
    CONFIRM_BTN = (By.CSS_SELECTOR, "#confirm-order-buttons-container input")
    SUCCESS_TITLE = (By.CSS_SELECTOR, ".title")

    def complete_checkout(self):
        self.select_existing_address(self.BILLING_DD)
        self.click(self.BILLING_CONTINUE)
        self.select_existing_address(self.SHIPPING_DD)
        self.click(self.SHIPPING_CONTINUE)
        self.click(self.SHIPPING_METHOD)
        self.click(self.SHIPPING_METHOD_CONTINUE)
        self.click(self.PAYMENT_METHOD)
        self.click(self.PAYMENT_METHOD_CONTINUE)
        self.click(self.PAYMENT_INFO_CONTINUE)
        self.click(self.CONFIRM_BTN)

    def get_success_message(self):
        return self.get_text(self.SUCCESS_TITLE)
