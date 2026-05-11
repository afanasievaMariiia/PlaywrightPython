import re
import time

from playwright.sync_api import Page, expect

def test_Suggestions(page: Page):
    page.goto("https://www.bing.com/")
    page.get_by_role("textbox").fill("playwright")
    time.sleep(2)
    suggestions = page.locator("#sa_sug_block").locator(".sa_tm").all_inner_texts()
    for suggestion in suggestions:
        print(suggestion)





    # page.locator(".sb_form_q").fill("playwright")
    # time.sleep(5)
    # suggestionsText = page.locator(".sa_tm").all_inner_texts()
    # for suggestion in suggestionsText:
    #     print(suggestion)
    #
    # time.sleep(5)






