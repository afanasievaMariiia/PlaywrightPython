import re
import time

from playwright.sync_api import Page, expect

# change the uRl , 2nd chaneg the frame url , 3rd chnage the klocator to enter the value

def test_drag(page: Page):
    page.goto("https://jqueryui.com/droppable/")
    frame1 = page.frame_locator(".demo-frame")

    frame1.locator("#draggable").hover()
    page.mouse.down()
    frame1.locator("#droppable").hover()
    page.mouse.up()





    #approach 1
    #frame1.locator("#draggable").drag_to(frame1.locator("#droppable"))
    # sourceElement = frame1.locator("#draggable")
    # destinationElement = frame1.locator("#droppable")
    # sourceElement.drag_to(destinationElement)



    time.sleep(5)


