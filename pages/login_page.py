from urllib.parse import urlsplit

from .base_page import BasePage
from .locators import LoginPageLocators


class LoginPage(BasePage):
    def should_be_login_page(self):
        path = urlsplit(self.browser.current_url).path
        assert path.rstrip("/").endswith("/accounts/login"), (
            f"Expected the login page, got {self.browser.current_url}"
        )
        assert self.is_element_present(LoginPageLocators.LOGIN_FORM), (
            "The login form is missing"
        )
        assert self.is_element_present(LoginPageLocators.REGISTER_FORM), (
            "The registration form is missing"
        )

    def register_new_user(self, email, password):
        self.browser.find_element(*LoginPageLocators.REGISTER_EMAIL).send_keys(email)
        self.browser.find_element(*LoginPageLocators.REGISTER_PASSWORD).send_keys(password)
        self.browser.find_element(*LoginPageLocators.CONFIRM_PASSWORD).send_keys(password)
        self.browser.find_element(*LoginPageLocators.REGISTER_BUTTON).click()
