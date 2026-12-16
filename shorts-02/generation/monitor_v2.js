const fs = require('node:fs');
const map = JSON.parse(fs.readFileSync('E:/syowa/anokoro/shorts-02/generation/map_v2.json','utf8'));
const statusPath = 'E:/syowa/anokoro/shorts-02/generation/status_v2.json';
const logPath = 'E:/syowa/anokoro/shorts-02/generation/monitor_v2.log';
function log(s){ fs.appendFileSync(logPath, new Date().toISOString()+' '+s+'\n'); }
(async () => {
  const st = {};
  for (;;) {
    let done = 0, err = 0;
    for (const [cut,id] of Object.entries(map)) {
      if (st[cut]?.done || st[cut]?.error) { st[cut].done ? done++ : err++; continue; }
      let entry = null;
      try { const r = await fetch('http://127.0.0.1:8188/history/'+id); const j = await r.json(); entry = j[id]; }
      catch(e) { log('fetch error '+cut+': '+e.message); }
      if (entry?.status?.completed) { st[cut] = { done:true, outputs: entry.outputs, status: entry.status }; done++; log('cut '+cut+' completed'); }
      else if (entry?.status?.status_str === 'error') { st[cut] = { error:true, status: entry.status }; err++; log('cut '+cut+' error'); }
    }
    fs.writeFileSync(statusPath, JSON.stringify(st, null, 2));
    if (done + err === 8) { log('ALL DONE done='+done+' err='+err); break; }
    await new Promise(r => setTimeout(r, 30000));
  }
})().catch(e => log('FATAL '+e.stack));