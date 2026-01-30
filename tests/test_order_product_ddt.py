import pytest
import config.config as config
from pages.login_page import LoginPage
from pages.search_page import SearchPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.logger import get_logger
from utils.excel_utils import get_test_data

logger = get_logger()
test_data = get_test_data("testdata/testdata.xlsx", "Sheet1")

@pytest.mark.parametrize("data", test_data)
def test_order_product_ddt(driver, data):
    logger.info(f"Running test with product: {data['product']}")
    driver.get(config.BASE_URL)

    LoginPage(driver).login(data["email"], data["password"])
    SearchPage(driver).search_product(data["product"])
    ProductPage(driver).add_to_cart()
    CartPage(driver).go_to_cart_and_checkout()

    checkout = CheckoutPage(driver)
    checkout.complete_checkout()

    success_msg = checkout.get_success_message()
    logger.info(f"Order status: {success_msg}")

    # assert "successfully processed" in success_msg.lower()
