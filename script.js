const inputField = document.getElementById("input-field");
const suggestions = document.querySelector(".suggestions");
const suggestionItems = document.querySelectorAll(".suggestions li");
const nextButton = document.getElementById("next-button");
const errorMessage = document.querySelector(".error-message");
const successContainer = document.querySelector(".success-container");

// Capture when user reaches the form
window.formStartTime = new Date().toISOString();

// Filter suggestions (prefix match by default)
function filterSuggestions(value, matchAnywhere = false) {
  let hasMatch = false;
  suggestionItems.forEach(item => {
    const text = item.textContent.toLowerCase();
    const match = matchAnywhere ? text.includes(value) : text.startsWith(value);
    item.style.display = match && value !== "" ? "block" : "none";
    if (match) hasMatch = true;
  });
  suggestions.style.display = hasMatch ? "block" : "none";
}

// Show suggestions while typing
inputField.addEventListener("input", () => {
  const value = inputField.value.toLowerCase();
  filterSuggestions(value, false);
});

// Click suggestion to fill input
suggestionItems.forEach(item => {
  item.addEventListener("click", () => {
    inputField.value = item.textContent;
    suggestions.style.display = "none";
  });
});

// Submit form
nextButton.addEventListener("click", async () => {
  const inputValue = inputField.value.trim();
  const valid = Array.from(suggestionItems).some(
    item => item.textContent.toLowerCase() === inputValue.toLowerCase()
  );

  const payload = {
    account_id: "test123",
    account_email: "test123@gmail.com",
    start_date: window.formStartTime,
    end_date: new Date().toISOString(),
    locale: navigator.language,
    text: inputValue,
    suggestion_list: Array.from(suggestionItems)
      .filter(item => item.textContent.toLowerCase().includes(inputValue.toLowerCase()))
      .map(item => item.textContent)
      .join(","),
    completed: valid
  };

  try {
    const response = await fetch("https://test.com/api/save-response", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });

    if (response.status === 200 && valid) {
      errorMessage.style.display = "none";
      successContainer.style.display = "block";
    } else {
      successContainer.style.display = "none";
      errorMessage.style.display = "block";
    }
  } catch (err) {
    console.error("Submission failed", err);
    successContainer.style.display = "none";
    errorMessage.style.display = "block";
  }
});
