import streamlit as st
from datetime import datetime

# --- Page setup ---
st.set_page_config(page_title="Autocomplete Form", layout="centered")

st.title("Autocomplete Form")

# --- Suggestions ---
suggestions = [
    "agile methodology",
    "agile methodology process",
    "agile methodology process testing"
]

# --- Input field ---
input_value = st.text_input("Enter a value:", placeholder="Type here...")

# --- Suggestion filtering ---
filtered = [s for s in suggestions if s.lower().startswith(input_value.lower())] if input_value else []

if filtered:
    st.write("Suggestions:")
    for s in filtered:
        if st.button(s):
            input_value = s

# --- Submit button ---
if st.button("Next"):
    valid = input_value.lower() in [s.lower() for s in suggestions]
    payload = {
        "account_id": "test123",
        "account_email": "test123@gmail.com",
        "start_date": datetime.now().isoformat(),
        "end_date": datetime.now().isoformat(),
        "locale": "en-IN",
        "text": input_value,
        "suggestion_list": ",".join([s for s in suggestions if input_value.lower() in s.lower()]),
        "completed": valid
    }

    if valid:
        st.success("Success! Your response has been recorded.")
        st.json(payload)
    else:
        st.error("Error: Invalid input. Please select a valid suggestion.")
