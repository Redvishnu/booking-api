import pytest
import json
import os
from utils.api_client import get_token


@pytest.fixture(scope="session")
def token():
    return get_token()


@pytest.fixture()
def sample_booking_payload():
    with open("test_data/booking_payload.json") as file:
        data = file.read()
        print(data)

    data_file = os.path.join(os.path.dirname(__file__), "..", "test_data", "booking_payload.json")
    with open(data_file, "r") as f:
        return json.load(f)
