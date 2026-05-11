from playwright.sync_api import Page
import time


def test_table(page: Page):
    page.goto("https://www.w3schools.com/html/html_tables.asp")

    tableRows = page.locator("#customers").get_by_role("row")
    rowCount = tableRows.count()
    print("rowCount:", rowCount)
    for i in range(1, rowCount):
        rowValue = tableRows.nth(i).locator("//td[3]").inner_text()
        print("rowValue:", rowValue)

