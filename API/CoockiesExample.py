import pytest
from playwright.async_api import Playwright
from playwright.sync_api import Page, expect
import json

@pytest.fixture(scope="session")
def request_context(playwright: Playwright):
    request=playwright.request.new_context()
    yield request
    request.dispose()

base_url = "https://restful-booker.herokuapp.com"

def read_json_file(file_path):
    fileInput=open(file_path,"r")
    inputData=json.load(fileInput)
    return inputData

def test_post_request(request_context):

    inputData = read_json_file("/Users/afanasieva_maria/PycharmProjects/PythonProject/PlaywrightPython/API/postdata.json")
    response = request_context.post("https://restful-booker.herokuapp.com/booking" , data= inputData )
    responseBody = response.json()
    cockies_info=request_context.storage_state()["cookies"]
    print(cockies_info)

    def test_getData(playwright: Playwright):
        request = playwright.request.new_context()
        fineInput = open("/Users/afanasieva_maria/PycharmProjects/PythonProject/PlaywrightPython/API/postdata.json",
                         "r")
        outputData = json.load(fineInput)
        response = request.get(f"https://gmail.com")

        cockies_info = request_context.storage_state()["cookies"]
        print(cockies_info)
