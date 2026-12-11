// Reference loader for approved asynchronous, single-script integrations only.
// No provider is enabled by default. No automatic tracking, consent inference or ad-block bypass.
export function createAdLoader({config,document:doc=globalThis.document,location:loc=globalThis.location,onStatus=()=>{}}) {
  let state='IDLE', node=null, consumed=false;
  function report(next){state=next;onStatus(next);return next;}
  function eligible() {
    if (!config || config.enabled!==true || config.production!==true || !doc || !loc) return false;
    if (!Array.isArray(config.publicPaths) || !config.publicPaths.includes(loc.pathname) || loc.search || loc.hash) return false;
    if (loc.protocol!=='https:' || loc.hostname!==config.hostname || loc.port || loc.hostname.endsWith('.pages.dev')) return false;
    if (typeof config.scriptURL!=='string' || !Array.isArray(config.allowedScriptOrigins)) return false;
    try {
      const url=new URL(config.scriptURL);
      return url.protocol==='https:' && !url.username && !url.password && !url.hash && config.allowedScriptOrigins.includes(url.origin);
    } catch { return false; }
  }
  return {
    get state(){return state;},
    start({consent=false}={}) {
      if(consumed) return state;
      if(!eligible()) return report('DISABLED');
      if(consent!==true) return report('WAITING_FOR_CONSENT');
      consumed=true;
      node=doc.createElement('script');
      node.async=true; node.src=config.scriptURL; node.referrerPolicy='no-referrer';
      node.onload=()=>{if(state==='LOADING')report('SCRIPT_LOADED');};
      node.onerror=()=>{if(state==='LOADING')report('SCRIPT_FAILED');};
      report('LOADING');
      try{doc.head.appendChild(node);}catch{report('SCRIPT_FAILED');}
      return state;
    },
    revoke({persistDenial,reload}={}) {
      if(typeof persistDenial!=='function' || typeof reload!=='function') throw new Error('Host must persist denial and reload into untagged document');
      persistDenial();
      const wasStarted=consumed;
      consumed=true;
      if(node)node.remove();
      report('REVOKED');
      // Removing a script does not stop already executed vendor code. Reload is essential.
      if(wasStarted)reload();
      return state;
    },
  };
}
