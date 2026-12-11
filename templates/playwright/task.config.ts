import { defineConfig } from '@playwright/test';
import base from './playwright.config';
export default defineConfig(base, {
  testMatch: 'task-contract.spec.ts',
  reporter: [['list'],['json',{outputFile:process.env.TASK_REPORT_PATH || 'release-evidence/task-report.json'}]],
  outputDir: process.env.TASK_RESULTS_DIR || 'task-test-results',
  ...(process.env.TASK_LIVE_SAFE === '1' ? {retries:0,workers:1,use:{...base.use,serviceWorkers:'block' as const}} : {}),
});
