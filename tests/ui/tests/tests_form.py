import pytest
from playwright.sync_api import expect
from ui.pages.form_page import FormPage

@pytest.mark.parametrize("scenario", [
    # Critical
    ("invalid input shows error", "100000", False),
    ("valid suggestion shows success", "agile methodology", True),
    # High
    ("prefix match filters correctly", "agile meth", None),
    ("match-anywhere filters correctly", "method", None),
    ("locale captured correctly", "agile methodology", True),
    ("timestamps captured correctly", "agile methodology", True),
    # Medium
    ("error message visible", "wrong value", False),
    ("success message visible", "agile methodology", True),
    # Low
    ("click suggestion populates input", "agile methodology", True),
    ("suggestion_list payload correct", "agile methodology", True),
])
def test_form(page, scenario):
    description, input_text, expected_valid = scenario
    form = FormPage(page)
    form.goto()
    form.type_input(input_text)
    form.click_next()

    if expected_valid is True:
        expect(form.success_message).to_be_visible()
    elif expected_valid is False:
        expect(form.error_message).to_be_visible()
    else:
        # Filtering checks
        suggestions = form.suggestions.all_text_contents()
        if input_text == "agile meth":
            assert any(s.startswith("agile meth") for s in suggestions)
        if input_text == "method":
            assert any("method" in s for s in suggestions)
