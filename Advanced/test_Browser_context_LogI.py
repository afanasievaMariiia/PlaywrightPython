import re
import time

from playwright.sync_api import Page, expect, Playwright


def test_AuthLogi(playwright: Playwright):
    # browser = playwright.chromium().launch(headless=False)
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context(http_credentials={"username": "admin", "password": "admin"})
    page = context.new_page()
    page.goto("https://the-internet.herokuapp.com/basic_auth")
    time.sleep(5)
    expect(page.locator("div.example p")).to_have_text("Congratulations! You must have the proper credentials.")

    context.close()
    browser.close()

    time.sleep(3)