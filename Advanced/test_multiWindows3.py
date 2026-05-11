import re
import time

from playwright.sync_api import Page, expect, Playwright


def test_multiWindow(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://homeloans.hdfc.bank.in/")
    page.wait_for_timeout(3000)

    def handle(page):
        page.wait_for_load_state()
        print(page.title())


    page.get_by_text("Blogs").first.click()
    page.wait_for_timeout(3000)
    allPages = context.pages
    print("Total nr:", len(allPages))
    childPage=allPages[1]
    childPage.wait_for_load_state()
    print("Child page:", childPage.title())
    print("Child page's url:", childPage.url)
    childPage.locator("#close-disclaimer").click()





    time.sleep(2)







