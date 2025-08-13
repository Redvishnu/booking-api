import requests
from config import config


def get_token():
    url = f"{config.BASE_URL}/auth"
    payload = {
        "username": config.USERNAME,
        "password": config.PASSWORD
    }
    response = requests.post(url, headers=config.HEADERS, json=payload)
    assert response.status_code == 200, f"Auth failed: {response.text}"
    return response.json()["token"]


def create_booking(payload):
    url = f"{config.BASE_URL}/booking"
    response = requests.post(url, headers=config.HEADERS, json=payload)
    assert response.status_code == 200, f"Create booking failed: {response.text}"
    return response.json()["bookingid"]


def update_booking(booking_id, token, payload):
    url = f"{config.BASE_URL}/booking/{booking_id}"
    headers = {
        "Content-Type": "application/json",
        "Cookie": f"token={token}"
    }
    return requests.put(url, headers=headers, json=payload)


def delete_booking(booking_id, token):
    url = f"{config.BASE_URL}/booking/{booking_id}"
    headers = {
        "Content-Type": "application/json",
        "Cookie": f"token={token}"
    }
    return requests.delete(url, headers=headers)
