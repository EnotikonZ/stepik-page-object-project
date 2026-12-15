from .base_page import BasePage
from .locators import BasketPageLocators


class BasketPage(BasePage):
    def should_be_empty(self):
        assert self.is_not_element_present(BasketPageLocators.PRODUCT_ROWS), (
            "A new basket contains products"
        )
        message = self.browser.find_element(*BasketPageLocators.EMPTY_MESSAGE)
        assert message.is_displayed() and message.text.strip(), (
            "The empty-basket message is missing or hidden"
        )
