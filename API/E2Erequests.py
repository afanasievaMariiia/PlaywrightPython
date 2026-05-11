from playwright.async_api import Playwright
from playwright.sync_api import Page, expect
import json


# def test_post_request(playwright:Playwright):
#     request=playwright.request.new_context()
#     fileinput = open("/Users/afanasieva_maria/PycharmProjects/PythonProject/PlaywrightPython/API/postdata.json", "r")
#     inputData = json.load(fileinput)
#
#     response = request.post("https://restful-booker.herokuapp.com/booking" , data= inputData )
#
#     responseBody = response.json()
#     #assert responseBody ==  inputdata
#     assert "bookingid" in responseBody
#     # assert responseBody ["booking"] ["firstname"] == inputData["firstname"]
#     # assert responseBody["booking"]["lastname"] == inputData["lastname"]
#
#     global booking_id
#     booking_id = responseBody["bookingid"]
#     print(responseBody)
#
# def test_getData(playwright: Playwright):
#         request = playwright.request.new_context()
#         fineInput = open("/Users/afanasieva_maria/PycharmProjects/PythonProject/PlaywrightPython/API/postdata.json", "r")
#         outputData = json.load(fineInput)
#         response = request.get(f"https://restful-booker.herokuapp.com/booking/{booking_id}")
#         print(response.status)
#         responseBody = response.json()
#         print(responseBody)
#         #assert responseBody == outputData
#
#
# def test_getAllBookings(playwright: Playwright):
#     request = playwright.request.new_context()
#     response = request.get(f"https://restful-booker.herokuapp.com/booking")
#     print(response.status)
#     responseBody = response.json()
#     print(responseBody)
#     assert response.status == 200
#     request.dispose()
#
# def test_getBookingsbyName(playwright: Playwright):
#     request = playwright.request.new_context()
#     queryparameters = {"firstname":"Susan", "lastname":"Jones"}
#     response = request.get("https://restful-booker.herokuapp.com/booking", params=queryparameters)
#     print(response.status)
#     responseBody = response.json()
#     print(response.status)
#     responseBody = response.json()
#     print(responseBody)
#     assert response.status == 200
#     request.dispose()
#
# def test_getBookingsbyDate(playwright: Playwright):
#     request = playwright.request.new_context()
#     queryparameters = {"checkin":"2021-09-29", "checkout":"2023-01-20"}
#     response = request.get("https://restful-booker.herokuapp.com/booking", params = queryparameters)
#     print(response.status)
#     responseBody = response.json()
#     print(response.status)
#     responseBody = response.json()
#     print(responseBody)
#     assert response.status == 200
#     request.dispose()
#
def test_accessTToken(playwright: Playwright):
    request = playwright.request.new_context()
    fileinput = open("/Users/afanasieva_maria/PycharmProjects/PythonProject/PlaywrightPython/API/auth.json", "r")
    inputData = json.load(fileinput)
    response = request.post("https://restful-booker.herokuapp.com/auth", data=inputData)
    print(response.status)
    responseBody = response.json()
    print(responseBody)
    assert response.status == 200
    assert "token" in responseBody
    global token
    token=responseBody["token"]
    print(token)
    request.dispose()

# def test_updateBooking(playwright: Playwright):
#     request = playwright.request.new_context()
#     fileinput = open("/Users/afanasieva_maria/PycharmProjects/PythonProject/PlaywrightPython/API/postdata.json", "r")
#     inputData = json.load(fileinput)
#     headers = {"Content-Type": "application/json", "Accept": "application/json",
#                "Cookie": f"token={token}"
#                 }
#     response = request.put(f"https://restful-booker.herokuapp.com/booking/3", data=inputData, headers=headers)
#     print(response.status)
#     responseBody = response.json()
#     print(responseBody)
#     assert response.status == 200
#     request.dispose()

# def test_partialUpdateBooking(playwright: Playwright):
#     request = playwright.request.new_context()
#     fileinput = open("/Users/afanasieva_maria/PycharmProjects/PythonProject/PlaywrightPython/API/partialUpdate.json",
#                          "r")
#     inputData = json.load(fileinput)
#     headers = {"Content-Type": "application/json", "Accept": "application/json",
#                    "Cookie": f"token={token}"
#                    }
#     response = request.patch(f"https://restful-booker.herokuapp.com/booking/3", data=inputData, headers=headers)
#     print(response.status)
#     responseBody = response.json()
#     print(responseBody)
#     assert response.status == 200
#     request.dispose()

def test_deleteBooking(playwright: Playwright):
    request = playwright.request.new_context()

    headers = {"Content-Type": "application/json", "Accept": "application/json",
                   "Cookie": f"token={token}"
                   }
    response = request.delete(f"https://restful-booker.herokuapp.com/booking/3", headers=headers)
    print(response.status)
    responseBody = response.text()
    print(responseBody)
    assert response.status == 201
    request.dispose()

