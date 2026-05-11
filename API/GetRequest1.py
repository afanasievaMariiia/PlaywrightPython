from playwright.async_api import Playwright
from playwright.sync_api import Page, expect
import json

def test_example(playwright:Playwright):
    request=playwright.request.new_context()

    response = request.get("https://api.restful-api.dev/objects?id=3&id=5&id=10")
    print(response.status)
    print(response.json())

def test_GtAPI2(playwright:Playwright):
    request=playwright.request.new_context()
    response = request.get("https://api.restful-api.dev/objects/7")
    print(response.status)
    responseBody = response.json()
    print(responseBody["name"])
    print(responseBody["data"]["price"])

def test_GtAPI3(playwright:Playwright):
    request=playwright.request.new_context()
    response = request.get("https://api.restful-api.dev/objects/7")
    print(response.status)
    responseBody = response.json()
    assert 'name' in responseBody
    assert 'id' in responseBody
    assert responseBody['name'] == 'Apple MacBook Pro 16'
    assert responseBody['id'] == '7'
    assert responseBody['data']['year'] == 2019
    assert responseBody['data']['price'] == 1849.99

def test_example(playwright:Playwright):
    request=playwright.request.new_context()
    fineInput=open("/Users/afanasieva_maria/PycharmProjects/PythonProject/PlaywrightPython/API/input.json", "r")
    outputData=json.load(fineInput)
    response = request.get("https://api.restful-api.dev/objects/7")
    print(response.status)
    responseBody = response.json()
    assert responseBody == outputData


def test_get2(playwright:Playwright):
    request=playwright.request.new_context()
    fineInput=open("/Users/afanasieva_maria/PycharmProjects/PythonProject/PlaywrightPython/API/input.json", "r")
    outputData=json.load(fineInput)
    response = request.get("https://restful-booker.herokuapp.com/booking/3")
    print(response.status)
    responseBody = response.json()
    print(responseBody)
    assert responseBody == outputData