import re
import time

from playwright.sync_api import Page, expect, Playwright


def test_VideoRecording(playwright: Playwright):
    # browser = playwright.chromium().launch(headless=False)
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context(record_video_dir="videos/")
    page = context.new_page()
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")
    time.sleep(5)

    context.close()
    browser.close()

    time.sleep(3)