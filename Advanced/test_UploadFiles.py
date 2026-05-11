import re
import time

from playwright.sync_api import Page, expect

def test_Upload(page: Page):
    page.goto("https://www.file.io/")
    page.locator('//label[@for = "select-files-input"]').set_input_files(["/Users/afanasieva_maria/PycharmProjects/PythonProject/PlaywrightPython/Advanced/data1.txt", "/Users/afanasieva_maria/PycharmProjects/PythonProject/PlaywrightPython/Advanced/data2.txt"])
    time.sleep(5)



    # page.locator("#file-upload").set_input_files("/Users/afanasieva_maria/PycharmProjects/PythonProject/PlaywrightPython/Advanced/data1.txt")
    # page.locator(".button").click()
    # #expect(page.locator("#uploaded-files")).to_have_text("data1.txt")
    # file_name= page.locator("#uploaded-files").inner_text()
    # print(file_name)
    # assert file_name == "data1.txt"
    #
    # time.sleep(5)





