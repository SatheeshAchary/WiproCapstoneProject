import time
from utilities.logger import get_logger
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


logger = get_logger()


class CheckoutPage:

    checkout_btn = (By.XPATH, "//div[@class='buy-btn']")
    first_name = (By.ID, "firstNameInput")
    last_name = (By.ID, "lastNameInput")
    address = (By.ID, "addressLine1Input")
    state = (By.ID, "provinceInput")
    postal = (By.ID, "postCodeInput")
    submit = (By.ID, "checkout-shipping-continue")
    download_receipt = (By.XPATH, "//a[@id='downloadpdf']")
    continueShopping = (By.XPATH, "//button[contains(text(),'Continue Shopping')]")
    logout = (By.XPATH, "//span[@id='signin']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def checkout(self):

        try:
            logger.info("Clicking Checkout button")

            checkout = self.driver.find_element(*self.checkout_btn)
            time.sleep(2)

            checkout.click()
            time.sleep(2)

            assert checkout is not None

        except Exception as e:
            logger.error(f"Checkout failed: {str(e)}")
            assert False

    def enter_details(self, first_name_value, last_name_value, address_value, state_value, postal_value):

        try:
            logger.info("Entering shipping details")

            first = self.wait.until(
                EC.element_to_be_clickable(self.first_name)
            )

            time.sleep(2)
            first.send_keys(first_name_value)

            time.sleep(2)
            self.wait.until(
                EC.element_to_be_clickable(self.last_name)
            ).send_keys(last_name_value)

            time.sleep(2)
            self.wait.until(
                EC.element_to_be_clickable(self.address)
            ).send_keys(address_value)

            time.sleep(2)
            self.wait.until(
                EC.element_to_be_clickable(self.state)
            ).send_keys(state_value)

            time.sleep(2)
            self.wait.until(
                EC.element_to_be_clickable(self.postal)
            ).send_keys(postal_value)

            time.sleep(2)

            submit_btn = self.wait.until(
                EC.element_to_be_clickable(self.submit)
            )

            submit_btn.click()
            time.sleep(3)

            assert submit_btn is not None

            logger.info("Shipping details submitted successfully")

        except Exception as e:
            logger.error(f"Checkout details failed: {str(e)}")
            assert False

    def download_Receipt(self):

        try:
            logger.info("Downloading receipt")

            receipt = self.wait.until(
                EC.element_to_be_clickable(self.download_receipt)
            )

            time.sleep(2)
            receipt.click()
            time.sleep(5)

            assert receipt is not None

        except Exception as e:
            logger.error(f"Receipt download failed: {str(e)}")
            assert False

    def continue_shopping(self):

        try:
            logger.info("Clicking Continue Shopping")

            cont = self.wait.until(
                EC.element_to_be_clickable(self.continueShopping)
            )

            time.sleep(2)
            cont.click()
            time.sleep(2)

            assert cont is not None

        except Exception as e:
            logger.error(f"Continue shopping failed: {str(e)}")
            assert False

    def logout_user(self):

        try:
            logger.info("Clicking Logout")

            logout_btn = self.wait.until(
                EC.element_to_be_clickable(self.logout)
            )

            time.sleep(2)
            logout_btn.click()
            time.sleep(2)

            assert logout_btn is not None

            logger.info("User logged out")

        except Exception as e:
            logger.error(f"Logout failed: {str(e)}")
            assert False