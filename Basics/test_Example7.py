import time
from playwright.sync_api import Page, expect


def test_XpathExample(page: Page) -> None:
    page.goto("https://www.bing.com/account/general")
    checkboxes = page.get_by_role("checkbox")
    count = checkboxes.count()
    print(f"Checkboxes count: ", count)

    for i in range(2):
        checkboxes.nth(i).uncheck()
        time.sleep(1)


    # page.locator("#adlt_set_strict").check()
    # time.sleep(1)
    # page.locator("#adlt_set_moderate").check()
    # time.sleep(1)
    # page.locator("#adlt_set_off").check()
    # time.sleep(1)



    # page.get_by_role("radio", name="Strict").check()
    # time.sleep(1)
    # page.get_by_role("radio", name="Moderate").check()
    # time.sleep(1)
    # page.get_by_role("radio", name="Off").first.check()
    # time.sleep(1)


    # page.get_by_label("Strict").check()
    # time.sleep(1)
    # page.get_by_label("Moderate").check()
    # time.sleep(1)
    # page.get_by_label("Off").first.check()
    # time.sleep(1)





