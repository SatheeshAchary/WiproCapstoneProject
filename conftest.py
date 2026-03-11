import os
from selenium import webdriver
from utilities.logger import get_logger
from datetime import datetime
from selenium.webdriver.common.by import By
import pytest


logger = get_logger()


@pytest.fixture(scope="function")
def setup():

    logger.info("Launching Chrome Browser")

    project_root = os.getcwd()
    download_path = os.path.join(project_root, "downloads")
    os.makedirs(download_path, exist_ok=True)

    chrome_options = webdriver.ChromeOptions()

    prefs = {
        "download.default_directory": download_path,
        "download.prompt_for_download": False,
        "download.directory_upgrade": True,
        "safebrowsing.enabled": True
    }

    chrome_options.add_experimental_option("prefs", prefs)

    driver = webdriver.Chrome(options=chrome_options)

    driver.maximize_window()
    driver.get("https://bstackdemo.com/")

    yield driver

    logger.info("Closing Browser")

    driver.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    if report.when == "call":

        driver = item.funcargs.get("setup", None)

        if driver:

            take_screenshot = False

            # condition 1: test failure
            if report.failed:
                take_screenshot = True

            # condition 2: login error detected
            try:
                error = driver.find_elements(By.XPATH, "//h3[contains(text(),'Invalid')]")
                if error:
                    take_screenshot = True
            except:
                pass

            if take_screenshot:

                screenshots_dir = "screenshots"
                os.makedirs(screenshots_dir, exist_ok=True)

                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

                file_name = f"{item.name}_{timestamp}.png"
                file_path = os.path.join(screenshots_dir, file_name)

                driver.save_screenshot(file_path)

                logger.info(f"Screenshot captured: {file_path}")