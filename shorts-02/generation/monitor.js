const fs = require('node:fs');
const map = {
  1:'799d1cda-7440-441b-b498-79566eb992af',
  2:'f695dc0a-f386-4df5-be13-9e4c9efb40c0',
  3:'e34b2ac1-4e4b-471e-baf4-af866d3dcad3',
  4:'c62bf7d5-446d-4763-8c34-332f4056f66b',
  5:'b7141248-9725-427b-b56d-5b7928786d9e',
  6:'da7e8763-d33a-4190-9971-e159538aef78',
  7:'a904828c-6075-4dd6-a94d-3cd4662eac3a',
  8:'7e6aa35e-a8c9-4309-95ad-e306460fa12d'
};
const statusPath = 'E:/syowa/anokoro/shorts-02/generation/status.json';
const logPath = 'E:/syowa/anokoro/shorts-02/generation/monitor.log';
function log(s){ fs.appendFileSync(logPath, new Date().toISOString()+' '+s+'\n'); }
(async () => {
  const st = {};
  for (;;) {
    let done = 0, err = 0;
    for (const [cut,id] of Object.entries(map)) {
      if (st[cut]?.done || st[cut]?.error) { st[cut].done ? done++ : err++; continue; }
      let entry = null;
      try {
        const r = await fetch('http://127.0.0.1:8188/history/'+id);
        const j = await r.json();
        entry = j[id];
      } catch(e) { log('fetch error '+cut+': '+e.message); }
      if (entry?.status?.completed) { st[cut] = { done:true, outputs: entry.outputs, status: entry.status }; done++; log('cut '+cut+' completed'); }
      else if (entry?.status?.status_str === 'error') { st[cut] = { error:true, status: entry.status }; err++; log('cut '+cut+' error'); }
    }
    fs.writeFileSync(statusPath, JSON.stringify(st, null, 2));
    if (done + err === 8) { log('ALL DONE done='+done+' err='+err); break; }
    await new Promise(r => setTimeout(r, 30000));
  }
})().catch(e => log('FATAL '+e.stack));