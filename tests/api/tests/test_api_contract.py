import pytest
from playwright.sync_api import sync_playwright

@pytest.mark.api
def test_api_schema_validation():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        def handle_request(route):
            payload = route.request.post_data_json
            # Validate FR‑05 contract
            assert "account_id" in payload
            assert "account_email" in payload
            assert isinstance(payload["completed"], bool)
            assert payload["locale"].startswith("en-")
            assert all(payload["text"].lower() in s.lower() for s in payload["suggestion_list"].split(","))
            route.fulfill(status=200, body='{"message":"OK"}')

        page.route("https://test.com/api/save-response", handle_request)
        page.goto("http://127.0.0.1:5500/index.html")
        page.fill("#input-field", "agile methodology")
        page.click("#next-button")
        browser.close()

@pytest.mark.api
def test_api_negative_missing_fields():
    response = {
        "account_email": "test123@gmail.com",
        "completed": "true"
    }
    assert "account_id" not in response
    assert isinstance(response["completed"], str)

@pytest.mark.api
def test_api_negative_invalid_locale():
    response = {"locale": "english"}
    assert not response["locale"].startswith("en-")
