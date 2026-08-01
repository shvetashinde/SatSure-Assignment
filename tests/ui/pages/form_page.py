from playwright.sync_api import Page

class FormPage:
    def __init__(self, page: Page):
        self.page = page
        self.input = page.locator("#input-field")
        self.next_button = page.locator("#next-button")
        self.success_message = page.locator(".success-container")
        self.error_message = page.locator(".error-message")
        self.suggestions = page.locator(".suggestions li")

    def goto(self):
        self.page.goto("http://127.0.0.1:5500/index.html")

    def type_input(self, text: str):
        self.input.fill(text)

    def press_key(self, key: str):
        self.page.keyboard.press(key)

    def click_next(self):
        self.next_button.click()

