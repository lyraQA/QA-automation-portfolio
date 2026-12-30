import requests

BASE_URL = "https://restful-booker.herokuapp.com"
HEADERS={"Accept":"application/json"}
TIMEOUT=10

def build_booking_payload():
    return {
        "firstname": "Lyra",
        "lastname": "Lin",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2027-01-15",
            "checkout": "2027-01-20"
        },
        "additionalneeds": "Breakfast"
    }
def create_booking(payload):
    return requests.post(
        f"{BASE_URL}/booking",
        json=payload,
        headers=HEADERS,
        timeout=TIMEOUT
    )
def test_create_booking():
    payload =build_booking_payload()
    headers =HEADERS
    response = create_booking(payload)
    assert response.status_code == 200,response.text
    result=response.json()
    
    assert "bookingid" in result
    assert  isinstance(result["bookingid"],int)
    assert result["bookingid"]>0
    assert result["booking"]==payload


def test_get_booking():
    payload = build_booking_payload()
    headers = HEADERS
    create_response = create_booking(payload)
    assert create_response.status_code==200,create_response.text
    create_result=create_response.json()
    assert "bookingid" in create_result
    booking_id = create_result["bookingid"]
    assert isinstance(booking_id, int)
    assert booking_id > 0
    assert create_result["booking"] == payload
    get_response = requests.get(
        f"{BASE_URL}/booking/{booking_id}",
        headers=headers,
        timeout=TIMEOUT
        )

    assert get_response.status_code==200,get_response.text
    get_result=get_response.json()
    assert get_result==create_result["booking"]

