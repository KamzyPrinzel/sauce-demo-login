from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utils.config import Config

class LoginPage(BasePage):
    username_field = (By.ID, "user-name")
    password_field = (By.ID, "password")
    login_btn = (By.ID, "login-button")
    error_message = (By.CSS_SELECTOR, "h3[data-test='error']")
    products_title = (By.CSS_SELECTOR, ".title")

    def get_url(self):
        self.open_url(Config.url)

    def login(self, username, password):
        self.enter_text(*self.username_field, username)
        self.enter_text(*self.password_field, password)
        self.click(*self.login_btn)

    def is_login_successful(self):
        return self.get_text(*self.products_title) == Config.expected_product_title
    
    def get_error_message(self):
        return self.get_text(*self.error_message)