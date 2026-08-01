import { defineConfig } from '@playwright/test';

export default defineConfig({
  testDir: './tests/ui/tests',
  use: {
    browserName: 'chromium',
    headless: false,
    baseURL: 'http://localhost:5500'
  }
});
