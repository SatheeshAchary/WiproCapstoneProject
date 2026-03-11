import pytest
from pages.login_page import LoginPage
from pages.product_page import ProductPage
from pages.checkout_page import CheckoutPage
from utilities.excel_utils import get_login_data
from utilities.logger import get_logger
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


logger = get_logger()

data = get_login_data()


@pytest.mark.parametrize("username,password,product,firstname,lastname,address,state,postal", data)
def test_checkout_flow(setup, username, password, product, firstname, lastname, address, state, postal):

    logger.info("Test Execution Started")

    driver = setup
    wait = WebDriverWait(driver, 15)

    try:

        # Login Step
        logger.info("Starting Login Process")
        login = LoginPage(driver)
        login.login(username, password)
        logger.info("Login step completed")

        logger.info("Waiting for product page to load")
        wait.until(EC.presence_of_element_located((By.CLASS_NAME, "shelf-item")))
        logger.info("Product page loaded successfully")

        # Add Product
        logger.info(f"Adding product number {product} to cart")
        product_page = ProductPage(driver)
        product_page.add_product(product)
        logger.info("Product added to cart")

        # Checkout
        logger.info("Proceeding to checkout")
        checkout = CheckoutPage(driver)
        checkout.checkout()
        logger.info("Checkout page opened")

        # Enter Details
        logger.info("Entering shipping details")
        checkout.enter_details(firstname, lastname, address, state, postal)
        logger.info("Shipping details submitted")

        # Download Receipt
        logger.info("Downloading order receipt")
        checkout.download_Receipt()
        logger.info("Receipt downloaded successfully")

        # Continue Shopping
        logger.info("Clicking Continue Shopping")
        checkout.continue_shopping()

        # Logout
        logger.info("Logging out from application")
        checkout.logout_user()

        logger.info("Test Execution Completed Successfully..")

        assert True

    except Exception as e:

        logger.error(f"Test failed due to error: {str(e)}")
        assert False