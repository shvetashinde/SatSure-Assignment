import { test, expect } from '@playwright/test';
import { FormPage } from '../pages/formPage.js';

test('Valid input shows success message', async ({ page }) => {
  const form = new FormPage(page);
  await form.goto();
  await form.typeInput('agile methodology');
  await form.clickNext();
  await expect(form.successMessage).toBeVisible();
});
