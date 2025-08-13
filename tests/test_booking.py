from utils.api_client import create_booking, update_booking, delete_booking

class TestBooking:

    def test_put_request(self, token, sample_booking_payload):
        booking_id = create_booking(sample_booking_payload)

        updated_payload = sample_booking_payload.copy()
        updated_payload["firstname"] = "vishnu"
        updated_payload["lastname"] = "vishnu"

        response = update_booking(booking_id, token, updated_payload)
        assert response.status_code == 200
        assert response.json()["firstname"] == "vishnu"

    def test_delete_booking(self, token, sample_booking_payload):
        booking_id = create_booking(sample_booking_payload)
        response = delete_booking(booking_id, token)
        assert response.status_code in (200, 201)





