# Tests for the web route. They use Flask's test client, which acts like
# a browser without starting a real server.
from app import app

# A client sends requests to our app and returns the replies.
client = app.test_client()

# A complete, valid patient, the same shape the website will send.
VALID_PATIENT = {
    "symptoms": ["chest pain", "dizziness"],
    "age": 42,
    "gender": "male",
    "duration": "few days",
    "previous": False,
}


def test_valid_patient_gets_a_recommendation():
    reply = client.post("/recommend", json=VALID_PATIENT)
    body = reply.get_json()
    assert reply.status_code == 200
    assert body["ok"] is True
    assert "specialist" in body["result"]


def test_invalid_patient_gets_a_clear_error():
    bad_patient = dict(VALID_PATIENT, symptoms=[])  # no symptoms
    reply = client.post("/recommend", json=bad_patient)
    body = reply.get_json()
    assert reply.status_code == 400
    assert body["ok"] is False
    assert "error" in body


def test_request_without_json_gets_an_error():
    reply = client.post("/recommend", data="not json")
    assert reply.status_code == 400
    assert reply.get_json()["ok"] is False