import re
import time

from playwright.sync_api import Page, expect

def test_Alert2(page: Page):
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")

    def handle_dialog(dialog):
        print("Dialog message:", dialog.message)
        print("Dialog type:", dialog.type)
        dialog.accept("maria")

        dialog.dismiss()

    page.on("dialog", handle_dialog)
    page.get_by_text("Click for JS Prompt").click()
    time.sleep(2)
    expect(page.locator("#result")).to_have_text("You entered: maria")





