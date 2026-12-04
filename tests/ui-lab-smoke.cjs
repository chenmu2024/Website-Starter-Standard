const fs = require('node:fs');
const assert = require('node:assert/strict');
const {chromium, firefox, webkit} = require('@playwright/test');
const html=fs.readFileSync('ui-engineering/prototypes/lab.html','utf8');
(async()=>{
  fs.mkdirSync('release-evidence/ui-lab',{recursive:true});
  for (const [name, engine] of Object.entries({chromium,firefox,webkit})) {
    const browser=await engine.launch();
    try {
      for (const [width,height] of [[390,844],[1440,900]]) {
        const page=await browser.newPage({viewport:{width,height},reducedMotion:'no-preference'});
        const errors=[]; page.on('pageerror',e=>errors.push(String(e)));
        await page.setContent(html);
        for (const mode of ['console','editorial','focus']) {
          await page.locator('nav button[data-mode="'+mode+'"]').click();
          assert.equal(await page.locator('.work').getAttribute('data-mode'),mode);
          await page.locator('#value').fill('254');
          assert.equal(await page.locator('#result').textContent(),'100');
          await page.locator('#unit').selectOption('in');
          assert.equal(await page.locator('#result').textContent(),'645.16');
          await page.locator('#value').fill('-1');
          assert.equal(await page.locator('#value').getAttribute('aria-invalid'),'true');
          assert.equal(await page.locator('#result').textContent(),'—');
          await page.locator('#reset').click();
          assert.equal(await page.locator('#result').textContent(),'39.370079');
          assert.equal(await page.locator('#value').getAttribute('aria-invalid'),null);
          assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'horizontal overflow');
          await page.screenshot({path:'release-evidence/ui-lab/'+name+'-'+width+'-'+mode+'.png',fullPage:true,animations:'disabled'});
        }
        await page.emulateMedia({reducedMotion:'reduce'});
        assert.equal(await page.locator('#reset').evaluate(e=>getComputedStyle(e).transitionDuration),'0s');
        assert.deepEqual(errors,[]);
        await page.close();
      }
    } finally {await browser.close();}
  }
  console.log('PASS: 3 engines, 2 viewports, 3 layouts, conversion/invalid/reset/overflow/reduced motion.');
})().catch(e=>{console.error(e);process.exit(1)});
