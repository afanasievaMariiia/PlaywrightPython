from playwright.sync_api import Page
import time


def test_table(page: Page):
    page.goto("https://www.amazon.com/")
    page.wait_for_timeout(5000)
    page.screenshot(path = "Advanced/screenshot.png")
    page.screenshot(path =f"Advanced/screenshots/amazon_homepage_{int(time.time())}.png", full_page=True)
    page.locator("#twotabsearchtextbox").screenshot(path = f"Advanced/screenshots/amazon_homepage_{int(time.time())}.png")