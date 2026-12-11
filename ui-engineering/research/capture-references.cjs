// Local, opt-in reference capture only. No screenshot upload or repository writes.
const {chromium}=require('playwright');
const fs=require('node:fs/promises'),path=require('node:path'),os=require('node:os');
const sources={
  desmos:'https://www.desmos.com/calculator',
  geogebra:'https://www.geogebra.org/calculator',
  excalidraw:'https://excalidraw.com/',
  photopea:'https://www.photopea.com/',
  musicca:'https://www.musicca.com/piano',
  mapchart:'https://www.mapchart.net/world.html'
};
(async()=>{
 if(!process.argv.includes('--permitted-local-review'))throw Error('Confirm that local reference capture is permitted by the source before running. Use --permitted-local-review and explicit source IDs.');
 const ids=process.argv.slice(2).filter(x=>x!=='--permitted-local-review');
 if(!ids.length||ids.some(x=>!Object.hasOwn(sources,x)))throw Error('Select permitted source IDs: '+Object.keys(sources).join(', '));
 const out=await fs.mkdtemp(path.join(os.tmpdir(),'ui-reference-review-'));
 const browser=await chromium.launch();const records=[];
 try{
 for(const id of [...new Set(ids)])for(const width of [1440,390]){
 const context=await browser.newContext({viewport:{width,height:900},reducedMotion:'reduce'});
 const page=await context.newPage();const record={id,source:sources[id],viewport:{width,height:900},captured_at:new Date().toISOString(),status:'NOT RUN',visual_review:'NOT RUN',reuse:'No permission assumed'};
 try{
 const response=await page.goto(sources[id],{waitUntil:'domcontentloaded',timeout:30000});record.http_status=response?.status()??null;record.final_url=page.url();record.title=await page.title();
 if(!response||!response.ok()||new URL(page.url()).hostname!==new URL(sources[id]).hostname){record.status='BLOCKED_OR_REDIRECT';continue}
 const visible=(await page.locator('body').innerText({timeout:5000})).slice(0,3000);
 if(/verify you are human|access denied|captcha|sign in to continue|log in to continue|enable javascript to continue|checking your browser/i.test(record.title+' '+visible)){record.status='BLOCKED_OR_RESTRICTED';continue}
 await page.screenshot({path:path.join(out,id+'-'+width+'.png'),fullPage:false,animations:'disabled',timeout:15000});
 record.status='CAPTURED_UNREVIEWED';record.local_artifact=id+'-'+width+'.png';
 }catch(e){record.status='ERROR';record.error=String(e).slice(0,300)}
 finally{records.push(record);await context.close()}
 }
 }finally{await browser.close();await fs.writeFile(path.join(out,'capture-log.json'),JSON.stringify(records,null,2)+'\n');console.log(JSON.stringify({out,records},null,2))}
})().catch(e=>{console.error(e);process.exit(1)});
