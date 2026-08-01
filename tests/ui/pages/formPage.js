export class FormPage {
  constructor(page) {
    this.page = page;
    // Define your element locators here
    this.inputField = page.locator('input[type="text"]'); // Update with your actual selector
    this.nextButton = page.locator('button:has-text("Next")'); // Update with your actual selector
    this.successMessage = page.locator('.success-msg'); // Update with your actual selector
  }

  async goto() {
    await this.page.goto('http://localhost:5500'); // Your development server URL
  }

  async typeInput(text) {
    await this.inputField.fill(text);
  }

  async clickNext() {
    await this.nextButton.click();
  }
}
