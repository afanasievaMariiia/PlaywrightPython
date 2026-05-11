from playwright.sync_api import Page
import time


def test_pick(page: Page):
    page.goto("https://jqueryui.com/datepicker/")
    frame1 = page.frame_locator(".demo-frame")
    #approach2



    #approach 1
    # frame1.locator(".hasDatepicker").click()
    # frame1.locator(".ui-icon-circle-triangle-e").click()
    # frame1.get_by_text("15").click()
    #
    # time.sleep(5)


