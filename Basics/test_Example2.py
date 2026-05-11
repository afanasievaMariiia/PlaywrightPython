import re
from datetime import time
import time

from playwright.sync_api import Page, expect


def test_XpathExample(page: Page) -> None:
    page.goto("https://developer.salesforce.com/")
    page.locator("//input")

    time.sleep(3)
