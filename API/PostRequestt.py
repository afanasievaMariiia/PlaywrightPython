from playwright.async_api import Playwright
from playwright.sync_api import Page, expect
import json


def test_post_request(playwright:Playwright):
    request=playwright.request.new_context()
    fileinput = open("/API/postdata.json", "r")
    inputData = json.load(fileinput)

    response = request.post("https://restful-booker.herokuapp.com/booking" , data= inputData )

    responseBody = response.json()
    #assert responseBody ==  inputdata
    assert "bookingid" in responseBody
    # assert responseBody ["booking"] ["firstname"] == inputData["firstname"]
    # assert responseBody["booking"]["lastname"] == inputData["lastname"]

    global booking_id
    print(responseBody)

    def test_getData(playwright: Playwright):
        request = playwright.request.new_context()
        fineInput = open("/API/postdata.json", "r")
        outputData = json.load(fineInput)
        response = request.get(f"https://restful-booker.herokuapp.com/booking/{booking_id}")
        print(response.status)
        responseBody = response.json()
        print(responseBody)
        #assert responseBody == outputData
