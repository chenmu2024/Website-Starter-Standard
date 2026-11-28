// Standalone Google Apps Script. Enable AnalyticsAdmin + AnalyticsData advanced services.
// Run setup once as the GA4 owner/Viewer. No website code or GA configuration is modified.
const TZ = 'Asia/Singapore';
const EMAIL = ''; // optional override; defaults to the authorized Google account
// Fill if the Google account also accesses non-owner properties. Empty = all authorized Web streams.
const ONLY_PROPERTIES = [];
// Optional production URL inventory, including sites not yet in GA4. HTTPS URLs only.
const SITE_URLS = [];
const AI = ['ChatGPT','Perplexity','Claude','Gemini','Copilot','DeepSeek','Grok','Kimi','Doubao','Poe','Qwen','Other AI'];
const HEADER = ['Date (property timezone)','Property','Stream ID','Default website host','Total sessions','AI sessions','AI share',...AI,'Status','Fetched at'];
const DISCOVERY = ['Property','Stream ID','Default URI','Measurement ID','Host','Status'];
function host_(input) {
  return String(input||'').trim().toLowerCase().replace(/^https?:\/\//,'').split(/[\/?#]/)[0].replace(/:\d+$/,'').replace(/^www\./,'');
}
function platform_(source,medium,channel) {
  const s=host_(source), h=d=>s===d||s.endsWith('.'+d);
  const aliases=[
    ['ChatGPT',['chatgpt.com','chat.openai.com','chatgpt']],
    ['Perplexity',['perplexity.ai','perplexity']],
    ['Claude',['claude.ai','claude']],
    ['Gemini',['gemini.google.com','bard.google.com','gemini']],
    ['Copilot',['copilot.microsoft.com','copilot']],
    ['DeepSeek',['chat.deepseek.com','deepseek']],
    ['Grok',['grok.com','grok']],
    ['Kimi',['kimi.com','kimi.moonshot.cn','kimi']],
    ['Doubao',['doubao.com','doubao']],
    ['Poe',['poe.com','poe']],
    ['Qwen',['qwen.ai','qwen']],
    ['Other AI',['meta.ai','you.com','chat.mistral.ai','phind.com']]
  ];
  for(const [name,domains] of aliases) if(domains.some(h)) return name;
  return /^ai[-_ ]assistant(s)?$/i.test(String(channel))||/^ai[-_ ]assistant(s)?$/i.test(String(medium))?'Other AI':'';
}
function page_(get,key) {
  const all=[]; let token;
  do { const res=get(token); all.push(...(res[key]||[])); token=res.nextPageToken; } while(token);
  return all;
}
function properties_() {
  const accounts=page_(token=>AnalyticsAdmin.AccountSummaries.list({pageSize:200,...(token?{pageToken:token}:{})}),'accountSummaries');
  return [...new Set(accounts.flatMap(a=>(a.propertySummaries||[]).map(p=>p.property)))].filter(p=>!ONLY_PROPERTIES.length||ONLY_PROPERTIES.includes(p));
}
function streams_(property) {
  return page_(token=>AnalyticsAdmin.Properties.DataStreams.list(property,{pageSize:200,...(token?{pageToken:token}:{})}),'dataStreams')
    .filter(s=>s.type==='WEB_DATA_STREAM'&&s.webStreamData)
    .map(s=>({id:s.name.split('/').pop(),uri:s.webStreamData.defaultUri||'',mid:s.webStreamData.measurementId||'',host:host_(s.webStreamData.defaultUri)}));
}
function dates_(zone) {
  const day=Utilities.formatDate(new Date(),zone,'yyyy-MM-dd');
  const base=new Date(day+'T12:00:00Z').getTime();
  return [3,2,1].map(n=>new Date(base-86400000*n).toISOString().slice(0,10));
}
function iso_(s){return s.slice(0,4)+'-'+s.slice(4,6)+'-'+s.slice(6,8);}
function report_(prop,dates,dims) {
  let offset=0, rows=[], warning=false, r;
  do {
    r=AnalyticsData.Properties.runReport({
      dateRanges:[{startDate:dates[0],endDate:dates[2]}],
      dimensions:dims.map(name=>({name})),metrics:[{name:'sessions'}],
      limit:100000,offset
    },prop);
    const batch=r.rows||[];rows.push(...batch);offset+=batch.length;
    const m=r.metadata||{};
    warning=warning||!!m.subjectToThresholding||!!m.dataLossFromOtherRow||!!(m.samplingMetadatas||[]).length;
    if(!batch.length&&offset<Number(r.rowCount||0))throw Error('Incomplete report pagination');
  }while(offset<Number(r.rowCount||0));
  return {rows,warning};
}
function sheet_(ss,name,head) {
  const sh=ss.getSheetByName(name)||ss.insertSheet(name);
  if(!sh.getLastRow()){sh.appendRow(head);sh.setFrozenRows(1);}
  return sh;
}
function replace_(sh,head,rows) {
  const old=sh.getLastRow();
  if(rows.length+1>sh.getMaxRows())sh.insertRowsAfter(sh.getMaxRows(),rows.length+1-sh.getMaxRows());
  if(rows.length)sh.getRange(2,1,rows.length,head.length).setValues(rows);
  if(old>rows.length+1)sh.getRange(rows.length+2,1,old-rows.length-1,head.length).clearContent();
}
function key_(row,zone) {
  const d=row[0] instanceof Date?Utilities.formatDate(row[0],zone,'yyyy-MM-dd'):String(row[0]);
  return [d,row[1],row[2]].join('|');
}
function setup() {
  const p=PropertiesService.getScriptProperties();
  const email=EMAIL.trim()||Session.getEffectiveUser().getEmail();
  if(!email)throw Error('Set EMAIL to your own reporting address.');
  if(!properties_().length)throw Error('No readable GA4 properties.');
  const ss=p.getProperty('SS_ID')?SpreadsheetApp.openById(p.getProperty('SS_ID')):SpreadsheetApp.create('Website AI Traffic Hub');
  ss.setSpreadsheetTimeZone(TZ);p.setProperties({SS_ID:ss.getId(),EMAIL:email});
  dailyReport();
  ScriptApp.getProjectTriggers().filter(t=>t.getHandlerFunction()==='dailyReport').forEach(t=>ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('dailyReport').timeBased().atHour(10).everyDays(1).inTimezone(TZ).create();
  console.log(ss.getUrl());
}
function dailyReport() {
  const lock=LockService.getScriptLock();if(!lock.tryLock(1000))return;
  try {
    const p=PropertiesService.getScriptProperties(),ss=SpreadsheetApp.openById(p.getProperty('SS_ID'));
    const sh=sheet_(ss,'Daily',HEADER), inv=sheet_(ss,'Streams',DISCOVERY);
    const old=sh.getLastRow()>1?sh.getRange(2,1,sh.getLastRow()-1,HEADER.length).getValues():[];
    const map=new Map(old.map(r=>[key_(r,TZ),r]));
    const errors=[], inventory=[], latest=[], start=Date.now(), stamp=new Date().toISOString();
    const props=properties_(); let completed=0;
    for(const prop of props){
      if(Date.now()-start>240000){errors.push(prop+': skipped (runtime budget)');continue;}
      try{
        const streams=streams_(prop);
        if(!streams.length)continue;
        const dates=dates_(AnalyticsAdmin.Properties.get(prop).timeZone||TZ);
        const totals=report_(prop,dates,['date','streamId']);
        const sources=report_(prop,dates,['date','streamId','sessionSource','sessionMedium','sessionDefaultChannelGroup']);
        const data=new Map(), active=new Set(streams.map(s=>s.id));
        for(const s of streams){
          inventory.push([prop,s.id,s.uri,s.mid,s.host,'DISCOVERED; mapping not runtime verified']);
          for(const d of dates)data.set(d+'|'+s.id,{total:0,ai:0,by:AI.map(()=>0)});
        }
        for(const r of totals.rows){
          const [d,id]=r.dimensionValues.map(v=>v.value), x=data.get(iso_(d)+'|'+id);
          if(x)x.total=Number(r.metricValues[0].value);
        }
        for(const r of sources.rows){
          const [d,id,source,medium,channel]=r.dimensionValues.map(v=>v.value);
          if(!active.has(id))continue;
          const x=data.get(iso_(d)+'|'+id),name=platform_(source,medium,channel);
          if(x&&name){const n=Number(r.metricValues[0].value);x.ai+=n;x.by[AI.indexOf(name)]+=n;}
        }
        for(const s of streams)for(const d of dates){
          const x=data.get(d+'|'+s.id), warning=totals.warning||sources.warning||x.ai>x.total;
          const row=[d,prop,s.id,s.host,x.total,x.ai,x.total?x.ai/x.total:'',...x.by,warning?'REVIEW: threshold/cardinality/sampling':'PROVISIONAL',stamp];
          map.set(key_(row,TZ),row);if(d===dates[1])latest.push(row);
        }
        completed++;
      }catch(e){errors.push(prop+': '+String(e).slice(0,300));}
    }
    if(!completed)throw Error(errors.length?errors.join('\n'):'No readable Web streams with completed reports.');
    const failed=new Set(errors.map(s=>s.split(':')[0]));
    for(const row of map.values())if(failed.has(String(row[1])))row[HEADER.length-2]='STALE: latest run failed/skipped';
    replace_(sh,HEADER,[...map.values()].sort((a,b)=>key_(b,TZ).localeCompare(key_(a,TZ))));
    replace_(inv,DISCOVERY,inventory);
    auditPublicSites_(ss,inventory);
    sh.getRange('G:G').setNumberFormat('0.00%');
    const counts=new Map();for(const row of inventory)if(row[4])counts.set(row[4],(counts.get(row[4])||0)+1);
    const lines=latest.map(r=>r[0]+' | '+(r[3]||r[1]+'/'+r[2])+' | ChatGPT '+r[7]+' | AI '+r[5]+' | sessions '+r[4]+(counts.get(r[3])>1?' | DUPLICATE HOST: review':'')+' | '+r[HEADER.length-2]);
    const body=['GA4 per-stream sessions; latest D-2 (property local date); D-1 also stored in Sheet.',
      'Stream default URI is a label, not verified hostname; do not sum overlapping streams/properties.',
      'Completed properties: '+completed+'/'+props.length,...lines,
      'Errors / skipped: '+(errors.length?errors.join('\n'):'none'),
      'Unknown/direct traffic is not attributed to AI. No historical data before tracking.',
      ss.getUrl()].join('\n');
    MailApp.sendEmail(p.getProperty('EMAIL'),'Daily AI traffic report',body);
  }finally{lock.releaseLock();}
}

function auditPublicSites_(ss,inventory){
  const head=['Website','HTTP status','GA4 literal IDs','GTM literal IDs','Discovered GA4 streams','HTML probe status','Checked at'];
  const urls=[...new Set(SITE_URLS.concat(inventory.map(r=>r[2])).filter(x=>/^https:\/\/[^/?#]+(?:\/[^?#]*)?$/i.test(String(x))))];
  const sh=sheet_(ss,'Coverage',head), rows=[], stamp=new Date().toISOString();
  for(let i=0;i<urls.length;i+=10){
    const batch=urls.slice(i,i+10);
    let responses;
    try{responses=UrlFetchApp.fetchAll(batch.map(url=>({url,muteHttpExceptions:true,followRedirects:true})));}catch(e){
      batch.forEach(url=>rows.push([url,'','','','','FETCH FAILED',stamp]));continue;
    }
    responses.forEach((res,j)=>{
      const url=batch[j],status=res.getResponseCode(),html=res.getContentText();
      const ids=[...new Set(html.match(/\bG-[A-Z0-9]{6,}\b/g)||[])];
      const gtm=[...new Set(html.match(/\bGTM-[A-Z0-9]{4,}\b/g)||[])];
      const found=inventory.filter(r=>r[4]===host_(url)).map(r=>r[3]);
      let state=status<200||status>=300?'HTTP ERROR':ids.length?'GA4 ID PRESENT; runtime not verified':gtm.length?'GTM present; GA4 unknown':'NO LITERAL ID; runtime unknown';
      if(ids.length&&found.length&&!ids.some(id=>found.includes(id)))state+='; ID differs from discovered stream';
      rows.push([url,status,ids.join(', '),gtm.join(', '),found.join(', '),state,stamp]);
    });
  }
  replace_(sh,head,rows);
}
