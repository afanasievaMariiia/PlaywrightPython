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
    #assert responseBody ==  inputdata
    assert "bookingid" in responseBody
    # assert responseBody ["booking"] ["firstname"] == inputData["firstname"]
    # assert responseBody["booking"]["lastname"] == inputData["lastname"]

    global booking_id
    booking_id = responseBody["bookingid"]
    print(responseBody)

def test_getData(request_context):

    inputData = read_json_file("/Users/afanasieva_maria/PycharmProjects/PythonProject/PlaywrightPython/API/postdata.json")
    response = request_context.get(f"{base_url}/booking/{booking_id}")
    print(response.status)
    responseBody = response.json()
    print(responseBody)
    #assert responseBody == outputData

def test_accessToken(request_context):
    inputData = read_json_file("/Users/afanasieva_maria/PycharmProjects/PythonProject/PlaywrightPython/API/auth.json")
    response = request_context.post("https://restful-booker.herokuapp.com/auth", data=inputData)
    print(response.status)
    responseBody = response.json()
    print(responseBody)
    assert response.status == 200
    assert "token" in responseBody
    global token
    token=responseBody["token"]
    print(token)


def test_partialUpdateBooking(request_context):

    inputData = read_json_file("/Users/afanasieva_maria/PycharmProjects/PythonProject/PlaywrightPython/API/partialUpdate.json")
    headers = {"Content-Type": "application/json", "Accept": "application/json",
                   "Cookie": f"token={token}"
                   }
    response = request_context.patch(f"https://restful-booker.herokuapp.com/booking/{booking_id}", data=inputData, headers=headers)
    print(response.status)
    responseBody = response.json()
    print(responseBody)
    assert response.status == 200


def test_updateBooking(request_context):
    inputData = read_json_file("/Users/afanasieva_maria/PycharmProjects/PythonProject/PlaywrightPython/API/postdata.json")

    headers = {"Content-Type": "application/json", "Accept": "application/json",
               "Cookie": f"token={token}"
                }
    response = request_context.put(f"https://restful-booker.herokuapp.com/booking/{booking_id}", data=inputData, headers=headers)
    print(response.status)
    responseBody = response.json()
    print(responseBody)
    assert response.status == 200



def test_deleteBooking(request_context):


    headers = {"Content-Type": "application/json", "Accept": "application/json",
                   "Cookie": f"token={token}"
                   }
    response = request_context.delete(f"https://restful-booker.herokuapp.com/booking/{booking_id}", headers=headers)
    print(response.status)
    responseBody = response.text()
    print(responseBody)
    assert response.status == 201


