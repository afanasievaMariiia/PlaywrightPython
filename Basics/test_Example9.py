import re
import time

from playwright.sync_api import Page, expect

def test_HandleDropDown(page: Page):
    page.goto("https://testpages.herokuapp.com/pages/forms/html-form/")
    time.sleep(1)
    # page.get_by_role("listbox").select_option(["Selection Item 1", "Selection Item 3"])
    multiSelectOptions = page.get_by_role("listbox").get_by_role("option").all_text_contents()
    for option in multiSelectOptions:
        print(option)


















