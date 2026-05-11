import re
import time

from playwright.sync_api import Page, expect, Playwright


def test_multiWindow2(playwright: Playwright):
   browser = playwright.chromium.launch(headless=False)
   context = browser.new_context()
   page = context.new_page()
   page.goto("https://homeloans.hdfc.bank.in/")
   page.wait_for_timeout(3000)
   page.get_by_text("Blogs").first.click()
   page.wait_for_timeout(30000)
   allPages = context.pages
   for pg in allPages:
       print(pg.url)
       if "Blog" in pg.title():
           pg.wait_for_timeout(30000)
           pg.locator("#close-disclaimer").click()
           break












