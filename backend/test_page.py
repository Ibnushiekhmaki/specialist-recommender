# Test that the main address returns the web page, not just a plain sentence.
from app import app

client = app.test_client()


def test_home_page_is_the_html_page():
    reply = client.get("/")
    assert reply.status_code == 200
    # reply.data holds the page as bytes, so we search for bytes (b"...").
    assert b"<html" in reply.data
    assert b"Specialist Guide" in reply.data
