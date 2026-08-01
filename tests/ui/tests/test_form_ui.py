import pytest
from playwright.sync_api import expect
from ui.pages.form_page import FormPage

@pytest.mark.ui
def test_tab_navigation(page):
    form = FormPage(page)
    form.goto()
    form.press_key("Tab")
    form.press_key("Tab")
    expect(form.next_button).to_be_focused()

@pytest.mark.ui
def test_enter_to_submit(page):
    form = FormPage(page)
    form.goto()
    form.type_input("agile methodology")
    form.press_key("Enter")
    expect(form.success_message).to_be_visible()

@pytest.mark.ui
def test_escape_to_clear(page):
    form = FormPage(page)
    form.goto()
    form.type_input("agile")
    form.press_key("Escape")
    expect(form.input).to_have_value("")

@pytest.mark.ui
def test_prefix_match(page):
    form = FormPage(page)
    form.goto()
    form.type_input("agile meth")
    suggestions = form.suggestions.all_text_contents()
    assert all(s.startswith("agile meth") for s in suggestions)

@pytest.mark.ui
def test_match_anywhere(page):
    form = FormPage(page)
    form.goto()
    form.type_input("method")
    suggestions = form.suggestions.all_text_contents()
    assert any("method" in s for s in suggestions)

@pytest.mark.ui
def test_click_suggestion(page):
    form = FormPage(page)
    form.goto()
    form.type_input("agile")
    form.suggestions.first.click()
    expect(form.input).to_have_value("agile methodology")

@pytest.mark.ui
def test_form_submission_success_error(page):
    form = FormPage(page)
    form.goto()
    form.type_input("agile methodology")
    form.click_next()
    expect(form.success_message).to_be_visible()
    form.type_input("100000")
    form.click_next()
    expect(form.error_message).to_be_visible()
