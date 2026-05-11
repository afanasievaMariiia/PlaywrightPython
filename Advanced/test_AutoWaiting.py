import re
import time

from playwright.sync_api import Page, expect

def test_AutoWait(page: Page):
    page.goto("http://uitestingplayground.com/ajax")

    page.locator("#ajaxButton").click()
    page.wait_for_timeout(0)
    page.wait_for_selector(".bg-success")
    #page.locator(".bg-success").wait_for(state="visible")
    confirmationMessage = page.locator(".bg-success").all_text_contents()
    print(confirmationMessage)






