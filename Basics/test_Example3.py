import time

from playwright.sync_api import Page, expect

def test_handleShadowElements(page: Page) -> None:
    page.goto("https://www.saucedemo.com/")
    # expect(page).to_have_title("Swag Labs")
    # expect(page).to_have_url("https://www.saucedemo.com/")
    # expect(page).not_to_have_title("llll")
    expect(page.locator("#login-button")).to_have_text("Login")
    expect(page.locator("#login-button")).to_contains_text("Login")

