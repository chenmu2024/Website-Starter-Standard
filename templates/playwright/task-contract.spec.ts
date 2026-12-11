import { test, expect } from '@playwright/test';
import { readFileSync, realpathSync } from 'node:fs';
import { resolve, relative, isAbsolute } from 'node:path';

const path = process.env.TASK_CONTRACT;
if (!path) throw new Error('TASK_CONTRACT required');
const data = JSON.parse(readFileSync(path, 'utf8'));
for (const task of data.tasks) {
  for (const viewport of [{width:390,height:844},{width:1440,height:900}]) {
    test(task.id+' '+viewport.width, async ({page}, testInfo) => {
      const errors: string[] = [];
      page.on('pageerror', e => errors.push(e.message));
      const live = process.env.TASK_LIVE_SAFE === '1';
      const origin = live ? new URL(process.env.QA_BASE_URL || '').origin : '';
      const denied: string[] = [];
      if (live) {
        await page.context().route('**/*', async route => {
          const req = route.request();
          const url = new URL(req.url());
          if (url.origin !== origin) { await route.abort(); return; }
          if (!['GET','HEAD'].includes(req.method())) {
            denied.push(req.method()+' '+url.pathname); await route.abort(); return;
          }
          await route.continue();
        });
        if (typeof page.context().routeWebSocket !== 'function') throw new Error('Live-safe mode needs routeWebSocket');
        await page.context().routeWebSocket('**/*', socket => socket.close());
        const version = await page.request.get(origin+'/build-info.json',{maxRedirects:0,headers:{'Cache-Control':'no-cache'}});
        expect(version.status()).toBe(200);
        expect((await version.json()).commit).toBe(process.env.TASK_EXPECTED_SHA);
      }
      await page.setViewportSize(viewport);
      const response = await page.goto(task.route);
      expect(response?.status()).toBe(200);
      if (live) expect(new URL(page.url()).origin).toBe(origin);
      for (const s of task.steps) {
        if (s.action === 'reload') { await page.reload(); continue; }
        const locator = page.locator(s.selector);
        switch(s.action) {
          case 'click': await locator.click(); break;
          case 'fill': await locator.fill(s.value); break;
          case 'select': await locator.selectOption(s.value); break;
          case 'press': await locator.press(s.value); break;
          case 'check': await locator.check(); break;
          case 'uncheck': await locator.uncheck(); break;
          case 'upload': {
            const root = realpathSync(resolve('tests/fixtures'));
            const target = realpathSync(resolve(s.value));
            const rel = relative(root,target);
            if (!rel || rel.startsWith('..') || isAbsolute(rel)) throw new Error('Fixture escapes directory');
            await locator.setInputFiles(target); break;
          }
          case 'assert_text': await expect(locator).toHaveText(s.value); break;
          case 'assert_value': await expect(locator).toHaveValue(s.value); break;
          case 'assert_visible': await expect(locator).toBeVisible(); break;
          case 'assert_enabled': await expect(locator).toBeEnabled(); break;
          case 'assert_count': await expect(locator).toHaveCount(s.value); break;
          default: throw new Error('Unknown task action: '+s.action);
        }
      }
      expect(errors).toEqual([]);
      if (live) { expect(denied).toEqual([]); expect(new URL(page.url()).origin).toBe(origin); }
      if (process.env.TASK_CAPTURE_SCREENSHOTS === '1') {
        await page.screenshot({path:testInfo.outputPath('task-result.png'),animations:'disabled'});
      }
    });
  }
}
