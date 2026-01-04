import pytest, allure
from utils.config import Config
from utils.logger import LogGen
from pages.login_page import LoginPage

logger = LogGen.loggen()

@allure.feature("Sauce Demo Login")
@allure.story("Successful Login")
def test_login_success(driver):
    logger.info("Starting the test")
    login_page = LoginPage(driver)

    logger.info("Fetching the URL")
    login_page.open_url(Config.url)
    
    logger.info ("Entering the Valid Credentials")
    login_page.login(Config.valid_username, Config.valid_password)
    
    logger.info ("Validating Login Success")
    assert login_page.is_login_successful(), "Login Failed with Valid Credentials"
    allure.attach(driver.get_screenshot_as_png(),
                  name = "Valid Login Screenshot",
                  attachment_type = allure.attachment_type.PNG)
    logger.info("Test Passed! User was logged in Successfully")

@allure.feature("Sauce Demo Login")
@allure.story("Failed Logins")
@pytest.mark.parametrize(
    "username, password, expected_error",
    Config.negative_login_data                     
)

def test_login_negative(driver, username, password, expected_error):
    logger.info("Starting the test")
    login_page = LoginPage(driver)

    logger.info("Fetching the URL")
    login_page.open_url(Config.url)
    
    logger.info("Entering Credentials")
    login_page.login(username, password)

    logger.info("Validating Error")
    actual_error = login_page.get_error_message()
    assert expected_error == actual_error
    allure.attach(
        driver.get_screenshot_as_png(),
        name = "Negative Login Screenshot",
        attachment_type = allure.attachment_type.PNG
    )
    logger.info("Negative Test Passed: The error messages were as expected")