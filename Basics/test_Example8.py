import time
from playwright.sync_api import Page, expect

def test_dropdown(page: Page) -> None:
    page.goto("https://www.salesforce.com/products/free-trial/developer/")
    # page.get_by_label("Country/Region").select_option( value = "Af")
    # time.sleep(2)

    # dropdown_options=page.get_by_role("combobox", name="Country/Region").get_by_role("option").all_text_contents()
    # print(f"Dropdown options: " , len(dropdown_options))
    # for option in dropdown_options:
    #     print(option)
    # # time.sleep(2)

    dropdownOptions = page.get_by_role("combobox", name="Country/Region").get_by_role("option").all_text_contents()
    print("Total dropdown options are :", len(dropdownOptions))
    for option in dropdownOptions:
        print(option)
