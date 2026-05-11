import time
from time import sleep

from playwright.sync_api import Page, expect



def test_mouseActions(page: Page, y=None) -> None:
    page.goto("https://ui.vision/demo/webtest/frames/")

    frame1 = page.frame(url="https://ui.vision/demo/webtest/frames/frame_3.html")
    frame1.locator("//input[@name='mytext3']").fill("Maria")

    frame2=frame1.child_frames
    frame2[0].locator("//*[@id='i6']/div[3]/div").click()
    sleep(5)
