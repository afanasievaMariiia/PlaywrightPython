import base64
import os

from playwright.sync_api import Page, expect, Playwright

def test_example(playwright: Playwright):
    request = playwright.request.new_context()
    token = os.environ["GITHUB_TOKEN"]
    response = request.get(f"https://api.github.com/user", headers={"Authorization": f"Bearer + {token}"})
    print(response.status)
    responseBody = response.json()
    print(response)
    print(responseBody)
