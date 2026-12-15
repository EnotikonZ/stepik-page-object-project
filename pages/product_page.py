from .base_page import BasePage
from .locators import ProductPageLocators


class ProductPage(BasePage):
    def add_product_to_basket(self):
        self.browser.find_element(*ProductPageLocators.ADD_TO_BASKET).click()

    def product_details(self):
        name = self.browser.find_element(*ProductPageLocators.PRODUCT_NAME).text
        price = self.browser.find_element(*ProductPageLocators.PRODUCT_PRICE).text
        return name, price

    def should_be_correct_product_in_basket(self, expected_name):
        actual_name = self.browser.find_element(
            *ProductPageLocators.ADDED_PRODUCT_NAME
        ).text
        assert actual_name == expected_name, (
            f"Expected {expected_name!r} in the basket message, got {actual_name!r}"
        )

    def should_be_correct_basket_total(self, expected_price):
        actual_price = self.browser.find_element(*ProductPageLocators.BASKET_TOTAL).text
        assert actual_price == expected_price, (
            f"Expected basket total {expected_price!r}, got {actual_price!r}"
        )

    def should_not_be_success_message(self):
        assert self.is_not_element_present(ProductPageLocators.SUCCESS_MESSAGE), (
            "The page shows a success message"
        )

    def should_disappear_success_message(self):
        assert self.is_disappeared(ProductPageLocators.SUCCESS_MESSAGE), (
            "The success message did not disappear"
        )
