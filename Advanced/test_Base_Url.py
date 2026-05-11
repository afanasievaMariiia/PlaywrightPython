import re
import time

from playwright.sync_api import Page, expect

def test_baseURL(base_url, page: Page):
    page.goto(base_url)






