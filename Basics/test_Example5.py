import time

from playwright.sync_api import Page, expect


def test_BrowserNavigattions(page: Page) -> None:
    page.goto("https://www.lebby.com/")
    page.get_by_text("Services").click()
    time.sleep(3)
    page.go_back()
