const fs=require('node:fs');
const assert=require('node:assert/strict');
const {chromium,firefox,webkit}=require('@playwright/test');
const root='ui-engineering/showcase/';
const html=fs.readFileSync(root+'index.html','utf8').replace(/<link rel="stylesheet" href="gallery.css">/,'').replace('<script src="gallery.js"></script>','');
const css=fs.readFileSync(root+'gallery.css','utf8'),js=fs.readFileSync(root+'gallery.js','utf8');
const cases=[
 ['precision',async p=>{await p.locator('#length').fill('100');assert.equal(await p.locator('#result').textContent(),'240,000')}],
 ['instrument',async p=>{await p.locator('#center').click();assert.equal(await p.locator('#result').textContent(),'0 cents')}],
 ['atlas',async p=>{await p.locator('.tile').first().click();assert.equal(await p.locator('#result').textContent(),'1');await p.locator('#clear').click();assert.equal(await p.locator('#result').textContent(),'0')}],
 ['material',async p=>{await p.locator('#hue').fill('90');assert.equal(await p.locator('#result').textContent(),'90° · 40%')}],
 ['utility',async p=>{await p.locator('#value').fill('254');assert.equal(await p.locator('#result').textContent(),'100 in');await p.locator('#value').fill('-1');assert.equal(await p.locator('#result').textContent(),'—');await p.locator('#value').fill('100')}],
 ['analytics',async p=>{await p.locator('#month').click();assert.equal(await p.locator('#result').textContent(),'500');assert.equal(await p.locator('.bar').count(),4)}],
 ['tactics',async p=>{await p.locator('#formation').selectOption('3-5-2');assert.equal(await p.locator('#result').textContent(),'3-5-2');assert.equal(await p.locator('.player').count(),11)}],
 ['collection',async p=>{await p.locator('#filter').fill('amber');assert.equal(await p.locator('.carditem').count(),1);await p.locator('.carditem').click();assert.equal(await p.locator('#result').textContent(),'Amber');await p.locator('#filter').fill('')}],
 ['learning',async p=>{await p.locator('#slope').fill('2');assert.equal(await p.locator('#result').textContent(),'y = 2x + 0')}],
 ['editorial',async p=>{await p.locator('#readsize').click();assert.equal(await p.locator('#result').textContent(),'Large reading size')}],
 ['play',async p=>{for(const i of [0,3,1,4,2])await p.locator('.cell').nth(i).click();assert.equal(await p.locator('#result').textContent(),'X wins');await p.locator('#restart').click();assert.equal(await p.locator('#result').textContent(),'X to play')}],
 ['developer',async p=>{await p.locator('#source').fill('{');await p.locator('#format').click();assert.equal(await p.locator('#result').textContent(),'Invalid JSON');await p.locator('#source').fill('{"n":2}');await p.locator('#format').click();assert.equal(await p.locator('#result').textContent(),'Valid JSON');assert.equal(JSON.parse(await p.locator('#formatted').textContent()).n,2)}]
];
(async()=>{
 fs.mkdirSync('release-evidence/ui-showcase',{recursive:true});
 for(const [name,engine] of Object.entries({chromium,firefox,webkit})){
  const browser=await engine.launch();
  try{
   for(const [width,height] of [[390,844],[1440,900]]){
    const p=await browser.newPage({viewport:{width,height},reducedMotion:'no-preference'});
    const errors=[];p.on('pageerror',e=>errors.push(String(e)));
    await p.setContent(html);await p.addStyleTag({content:css});await p.addScriptTag({content:js});
    assert.equal(await p.locator('#demo option').count(),12);
    for(const [id,action] of cases){
     await p.locator('#demo').selectOption(id);
     assert.equal(await p.locator('#surface').getAttribute('data-demo'),id);
     await action(p);
     assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),name+' '+width+' '+id+' horizontal overflow');
     await p.screenshot({path:'release-evidence/ui-showcase/'+name+'-'+width+'-'+id+'.png',fullPage:true,animations:'disabled'});
     await p.locator('#theme').click();
     assert(['light','dark'].includes(await p.locator('#surface').getAttribute('data-theme')));
     assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'theme overflow '+id);
     await p.locator('#theme').click();
    }
    await p.emulateMedia({reducedMotion:'reduce'});
    assert.equal(await p.locator('#theme').evaluate(e=>getComputedStyle(e).transitionDuration),'0s');
    assert.deepEqual(errors,[]);
    await p.close();
   }
  }finally{await browser.close()}
 }
 console.log('PASS: 12 working demos × 3 engines × 2 viewports; actions, theme, overflow and reduced motion.');
})().catch(e=>{console.error(e);process.exit(1)});
