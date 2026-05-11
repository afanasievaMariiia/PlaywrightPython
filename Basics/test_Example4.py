import time

from playwright.sync_api import Page, expect

def test_softAssertions(page: Page) -> None:
    page.goto("https://www.bing.com/account/general?ru")
    expect(page.locator("#enASset")).to_be_checked()