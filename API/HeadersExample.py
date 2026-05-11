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
    responseHeaders = response.headers
    # print(responseHeaders)
    #print(response.headers["content-type"])
    assert "etag" in response.headers

