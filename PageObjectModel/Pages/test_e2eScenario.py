from playwright.async_api import Page
from loginPage import LoginPage
from homePage import HomePage
from cartPage import CartPage
from infoPage import InfoPage
from overviewPage import OverviewPage


def test_Scenario1(page: Page):
    page.goto("https://www.saucedemo.com")
    login_page = LoginPage(page)
    login_page.login_to_application("standard_user", "secret_sauce")

    home_page = HomePage(page)
    home_page.add_first_product_to_cart()


    cart_page = CartPage(page)
    cart_page.proceed_checkout_button()

    info_page = InfoPage(page)
    info_page.fill_checkout_information("Maria", "John", "12344")

    overview_page = OverviewPage(page)
    overview_page.placeOrder()

    page.wait_for_timeout(4000)
    home_page.logout_from_application()



