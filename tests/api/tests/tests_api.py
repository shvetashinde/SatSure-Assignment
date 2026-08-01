import pytest
from playwright.sync_api import expect

def test_api_payload(page):
    # Mock backend response
    def handle_request(route):
        payload = route.request.post_data_json
        assert payload["account_email"] == "test123@gmail.com"
        assert payload["locale"] == "en-IN"
        assert isinstance(payload["completed"], bool)
        route.fulfill(status=200, body='{"message":"OK"}')

    page.route("https://test.com/api/save-response", handle_request)

    page.goto("http://127.0.0.1:5500/index.html")
    page.fill("#input-field", "agile methodology")
    page.click("#next-button")

    expect(page.locator(".success-container")).to_be_visible()
