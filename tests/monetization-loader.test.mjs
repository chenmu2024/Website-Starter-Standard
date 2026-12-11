import test from 'node:test';
import assert from 'node:assert/strict';
import {createAdLoader} from '../monetization/ad-loader.mjs';
function fixture(overrides={},location={}) {
  const scripts=[],states=[];
  const doc={createElement:()=>({remove(){this.removed=true;}}),head:{appendChild(n){scripts.push(n);}}};
  const config={enabled:true,production:true,hostname:'tool.example.org',publicPaths:['/'],scriptURL:'https://ads.example.org/example.js',allowedScriptOrigins:['https://ads.example.org'],...overrides};
  const loc={protocol:'https:',hostname:'tool.example.org',pathname:'/',search:'',hash:'',port:'',...location};
  return {scripts,states,loader:createAdLoader({config,document:doc,location:loc,onStatus:s=>states.push(s)})};
}
test('default denial and one authorized load',()=>{
  const f=fixture();assert.equal(f.loader.start(),'WAITING_FOR_CONSENT');assert.equal(f.scripts.length,0);
  assert.equal(f.loader.start({consent:true}),'LOADING');f.loader.start({consent:true});assert.equal(f.scripts.length,1);
  f.scripts[0].onload();assert.equal(f.loader.state,'SCRIPT_LOADED');
});
test('disabled, preview, private, query, hash and unapproved origin',()=>{
  for(const [cfg,loc] of [[{enabled:false},{}],[{production:false},{}],[{},{hostname:'tool.pages.dev'}],[{},{pathname:'/private'}],[{},{search:'?q=private'}],[{},{hash:'#private'}],[{scriptURL:'https://unapproved.example.org/a.js'},{}],[{},{protocol:'http:'}]]){
    const f=fixture(cfg,loc);assert.equal(f.loader.start({consent:true}),'DISABLED');assert.equal(f.scripts.length,0);
  }
});
test('load failure and withdrawal do not retry',()=>{
  const f=fixture();f.loader.start({consent:true});f.scripts[0].onerror();assert.equal(f.loader.state,'SCRIPT_FAILED');
  let events=[];f.loader.revoke({persistDenial:()=>events.push('deny'),reload:()=>events.push('reload')});
  assert.deepEqual(events,['deny','reload']);assert.equal(f.scripts[0].removed,true);
  f.loader.start({consent:true});assert.equal(f.scripts.length,1);assert.equal(f.loader.state,'REVOKED');
});
test('withdraw before loading prevents later start',()=>{
  const f=fixture();let denied=false;f.loader.revoke({persistDenial:()=>{denied=true},reload:()=>assert.fail('unnecessary reload')});
  assert.equal(denied,true);f.loader.start({consent:true});assert.equal(f.scripts.length,0);
});
