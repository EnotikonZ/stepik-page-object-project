import math
import re

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from .locators import BasePageLocators


class BasePage:
    def __init__(self, browser, url):
        self.browser = browser
        self.url = url

    def open(self):
        self.browser.get(self.url)

    def is_element_present(self, locator):
        return bool(self.browser.find_elements(*locator))

    def is_not_element_present(self, locator, timeout=4):
        try:
            WebDriverWait(self.browser, timeout).until(
                EC.presence_of_element_located(locator)
            )
        except TimeoutException:
            return True
        return False

    def is_disappeared(self, locator, timeout=4):
        try:
            WebDriverWait(self.browser, timeout).until_not(
                EC.presence_of_element_located(locator)
            )
        except TimeoutException:
            return False
        return True

    def go_to_login_page(self):
        self.browser.find_element(*BasePageLocators.LOGIN_LINK).click()

    def go_to_basket_page(self):
        self.browser.find_element(*BasePageLocators.BASKET_LINK).click()

    def should_be_login_link(self):
        assert self.is_element_present(BasePageLocators.LOGIN_LINK), (
            "The login link is missing"
        )

    def should_be_authorized_user(self):
        WebDriverWait(self.browser, 10).until(
            EC.visibility_of_element_located(BasePageLocators.USER_ICON),
            "The user icon did not appear after registration",
        )

    def solve_quiz_and_get_code(self):
        """Handle the optional math prompt on the course's demo product pages."""
        wait = WebDriverWait(self.browser, 2)
        try:
            quiz = wait.until(EC.alert_is_present())
        except TimeoutException:
            return None

        match = re.fullmatch(r"Solve quiz:\s*(-?\d+(?:\.\d+)?)", quiz.text.strip())
        assert match is not None, f"Unexpected promotion prompt: {quiz.text!r}"
        value = float(match.group(1))
        quiz.send_keys(str(math.log(abs(12 * math.sin(value)))))
        quiz.accept()

        try:
            result = wait.until(EC.alert_is_present())
        except TimeoutException:
            return None
        code = result.text
        print(code)
        result.accept()
        return code
