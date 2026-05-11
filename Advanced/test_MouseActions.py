import time

from playwright.sync_api import Page, expect



def test_mouseActions(page: Page, y=None) -> None:
    page.goto("https://www.saucedemo.com/")
    #page.locator("#user-name").dblclick()

    #page.locator("#login-button").click(button="right")

    #page.locator("#login-button").click( position = { x:0, y: 0} )

    page.locator("#user-name").click()
    #page.locator("#user-name").press_sequentially("Maria")
    page.locator("#user-name").press_sequentially("Maria", delay=500)


    time.sleep(3)
