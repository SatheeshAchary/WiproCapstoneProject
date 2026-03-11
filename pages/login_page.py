import time
from utilities.logger import get_logger
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys


logger = get_logger()


class LoginPage:

    signin = (By.ID, "signin")
    username = (By.ID, "react-select-2-input")
    password = (By.ID, "react-select-3-input")
    login_btn = (By.ID, "login-btn")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def login(self, username, password):

        try:
            logger.info("Clicking Sign In button")
            self.wait.until(EC.element_to_be_clickable(self.signin)).click()
            time.sleep(2)

            logger.info("Entering Username")
            user = self.wait.until(EC.visibility_of_element_located(self.username))
            user.send_keys(username)
            user.send_keys(Keys.ENTER)
            time.sleep(2)

            logger.info("Entering Password")
            pwd = self.wait.until(EC.visibility_of_element_located(self.password))
            pwd.send_keys(password)
            pwd.send_keys(Keys.ENTER)
            time.sleep(2)

            login_button = self.wait.until(EC.element_to_be_clickable(self.login_btn))
            self.driver.execute_script("arguments[0].scrollIntoView();", login_button)
            time.sleep(2)

            logger.info("Clicking Login button")
            login_button.click()
            time.sleep(3)

            # assertion
            logout_btn = self.wait.until(
                EC.visibility_of_element_located((By.ID, "signin"))
            )

            assert logout_btn is not None

            logger.info("Login successful")

        except Exception as e:
            logger.error(f"Login failed: {str(e)}")
            assert False