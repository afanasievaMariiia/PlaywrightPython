import time
from time import sleep

from playwright.sync_api import Page, expect

def test_E2Escenario(page: Page):
    page.goto("https://www.saucedemo.com/")
    #login

    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")

    #add to cart
    page.get_by_role("button", name="Add to cart").first.click()
    page.locator(".shopping_cart_link").click()
    expect(page).to_have_url("https://www.saucedemo.com/cart.html")
    page.locator("#checkout").click()

    #checkoutt
    page.get_by_placeholder("First Name").fill("Maria")
    page.get_by_placeholder("Last Name").fill("John")
    page.get_by_placeholder("Zip/Postal Code").fill("12344")
    page.get_by_role("button", name="continue").click()
    expect(page).to_have_url("https://www.saucedemo.com/checkout-step-two.html")
    page.get_by_role("button", name="finish").click()
    #expect(page).to_have_url("https://www.saucedemo.com/checkout-complete.html")
    page.locator("#back-to-products").click()
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")












