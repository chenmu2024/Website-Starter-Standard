import { defineConfig } from '@playwright/test';
import base from './playwright.config';
export default defineConfig(base, {
  testMatch: 'task-contract.spec.ts',
  reporter: [['list'],['json',{outputFile:'release-evidence/task-report.json'}]],
  outputDir: 'task-test-results',
});
