from uuid import uuid4

import pytest

from pages.basket_page import BasketPage
from pages.login_page import LoginPage
from pages.product_page import ProductPage


STORE_URL = "https://selenium1py.pythonanywhere.com"
PRODUCT_URL = f"{STORE_URL}/catalogue/coders-at-work_207/"
LOGIN_URL = f"{STORE_URL}/accounts/login/"

PROMOTIONS = [
    pytest.param(
        f"{PRODUCT_URL}?promo=offer{number}",
        id=f"offer{number}",
        marks=pytest.mark.xfail(
            reason="offer7 alters the product name in the confirmation",
            strict=True,
        ) if number == 7 else (),
    )
    for number in range(10)
]


def check_addition_to_basket(page):
    name, price = page.product_details()
    page.add_product_to_basket()
    page.solve_quiz_and_get_code()
    page.should_be_correct_product_in_basket(name)
    page.should_be_correct_basket_total(price)


@pytest.mark.need_review
@pytest.mark.parametrize("url", PROMOTIONS)
def test_guest_can_add_product_to_basket(browser, url):
    page = ProductPage(browser, url)
    page.open()
    check_addition_to_basket(page)


@pytest.mark.xfail(reason="Adding a product displays a success message")
def test_guest_cant_see_success_message_after_adding_product_to_basket(browser):
    page = ProductPage(browser, PRODUCT_URL)
    page.open()
    page.add_product_to_basket()
    page.should_not_be_success_message()


def test_guest_cant_see_success_message(browser):
    page = ProductPage(browser, PRODUCT_URL)
    page.open()
    page.should_not_be_success_message()


@pytest.mark.xfail(reason="The success message stays visible until dismissed")
def test_message_disappeared_after_adding_product_to_basket(browser):
    page = ProductPage(browser, PRODUCT_URL)
    page.open()
    page.add_product_to_basket()
    page.should_disappear_success_message()


def test_guest_should_see_login_link_on_product_page(browser):
    page = ProductPage(browser, PRODUCT_URL)
    page.open()
    page.should_be_login_link()


@pytest.mark.need_review
def test_guest_can_go_to_login_page_from_product_page(browser):
    page = ProductPage(browser, PRODUCT_URL)
    page.open()
    page.go_to_login_page()
    LoginPage(browser, browser.current_url).should_be_login_page()


@pytest.mark.need_review
def test_guest_cant_see_product_in_basket_opened_from_product_page(browser):
    page = ProductPage(browser, PRODUCT_URL)
    page.open()
    page.go_to_basket_page()
    BasketPage(browser, browser.current_url).should_be_empty()


class TestUserAddToBasketFromProductPage:
    @pytest.fixture(autouse=True)
    def setup(self, browser):
        page = LoginPage(browser, LOGIN_URL)
        page.open()
        email = f"stepik-{uuid4().hex}@example.com"
        password = f"Stepik!{uuid4().hex}"
        page.register_new_user(email, password)
        page.should_be_authorized_user()

    def test_user_cant_see_success_message(self, browser):
        page = ProductPage(browser, PRODUCT_URL)
        page.open()
        page.should_not_be_success_message()

    @pytest.mark.need_review
    def test_user_can_add_product_to_basket(self, browser):
        page = ProductPage(browser, PRODUCT_URL)
        page.open()
        check_addition_to_basket(page)
