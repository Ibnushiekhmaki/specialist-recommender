# Tests for the list of symptoms the web page will show as buttons.
from app import app
from database import get_all_symptoms

client = app.test_client()


def test_get_all_symptoms_returns_a_list_of_names():
    symptoms = get_all_symptoms()
    assert isinstance(symptoms, list)
    assert len(symptoms) > 0
    # "chest pain" is a symptom already in our rules.
    assert "chest pain" in symptoms


def test_symptoms_route_returns_the_list():
    reply = client.get("/symptoms")
    body = reply.get_json()
    assert reply.status_code == 200
    assert body["ok"] is True
    assert "chest pain" in body["symptoms"]