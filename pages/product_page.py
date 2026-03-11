import time
from utilities.logger import get_logger
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains


logger = get_logger()


class ProductPage:

    first_product = (By.XPATH, "(//div[@class='shelf-item'])[1]")
    add_to_cart_btn = (By.XPATH, "//div[@id='1']//div[@class='shelf-item__buy-btn'][normalize-space()='Add to cart']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)
        self.actions = ActionChains(driver)

    def add_product(self, product_index):

        try:

            product = self.wait.until(
                EC.visibility_of_element_located(
                    (By.XPATH, f"(//div[@class='shelf-item'])[{product_index}]")
                )
            )

            time.sleep(2)

            self.driver.execute_script(
                "arguments[0].scrollIntoView({block:'center'});", product
            )

            time.sleep(2)

            self.actions.move_to_element(product).perform()

            time.sleep(2)

            logger.info("Clicking Add to Cart")

            add_btn = self.wait.until(
                EC.element_to_be_clickable(
                    (By.XPATH, f"(//div[@class='shelf-item'])[{product_index}]//div[text()='Add to cart']")
                )
            )

            add_btn.click()
            time.sleep(3)

            # assertion
            assert add_btn is not None

            logger.info("Product added successfully")

        except Exception as e:
            logger.error(f"Failed to add product: {str(e)}")
            assert False

