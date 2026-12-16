# shorts-03 カット生成モニタ: map.json のジョブをポーリングし、完了分を segments/cutN.mp4 に保存する
import json, pathlib, time, urllib.request, urllib.error, datetime

ROOT = pathlib.Path('E:/syowa/anokoro/shorts-03/generation')
TOKEN = pathlib.Path('E:/FreeVideo/runtime/FreeVideo-engine/agent/token').read_text().strip()
API = 'http://127.0.0.1:8188/freevideo/agent/v1'
OUT = ROOT / 'segments'
OUT.mkdir(exist_ok=True)
LOG = ROOT / 'monitor.log'
STATUS = ROOT / 'status.json'

def log(msg):
    line = datetime.datetime.now().isoformat(timespec='seconds') + ' ' + msg
    print(line, flush=True)
    with LOG.open('a', encoding='utf-8') as f:
        f.write(line + '\n')

def get(path):
    req = urllib.request.Request(API + path, headers={'Authorization': f'Bearer {TOKEN}'})
    return json.loads(urllib.request.urlopen(req, timeout=60).read())

def download(url, dest):
    req = urllib.request.Request('http://127.0.0.1:8188' + url, headers={'Authorization': f'Bearer {TOKEN}'})
    with urllib.request.urlopen(req, timeout=300) as r, dest.open('wb') as f:
        while True:
            chunk = r.read(1 << 20)
            if not chunk:
                break
            f.write(chunk)

def main():
    mapping = json.loads((ROOT / 'map.json').read_text(encoding='utf-8'))
    # map.json values may be {'id':..} or plain id strings
    jobs = {}
    for cut, v in mapping.items():
        jid = v['id'] if isinstance(v, dict) else v
        if jid:
            jobs[int(cut)] = jid
    state = {}
    log(f'start: {len(jobs)} cuts')
    while True:
        for cut, jid in jobs.items():
            if state.get(cut, {}).get('done'):
                continue
            try:
                j = get(f'/jobs/{jid}')
            except Exception as e:
                log(f'cut{cut} poll error: {e}')
                continue
            status = j.get('status')
            if status == 'succeeded':
                try:
                    url = j['result']['video']['url']
                    dest = OUT / f'cut{cut}.mp4'
                    download(url, dest)
                    state[cut] = {'done': True, 'file': str(dest), 'seconds': j['result'].get('seconds')}
                    log(f'cut{cut} DONE -> {dest.name} ({j["result"].get("seconds")}s)')
                except Exception as e:
                    state[cut] = {'done': True, 'error': f'download: {e}'}
                    log(f'cut{cut} download error: {e}')
            elif status in ('failed', 'cancelled'):
                state[cut] = {'done': True, 'error': status, 'detail': str(j.get('error') or j.get('result'))[:300]}
                log(f'cut{cut} {status.upper()}')
            else:
                prog = (j.get('progress') or {}).get('fraction')
                state[cut] = {'status': status, 'progress': prog}
        STATUS.write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding='utf-8')
        if all(state.get(c, {}).get('done') for c in jobs):
            log('ALL DONE')
            break
        time.sleep(30)

if __name__ == '__main__':
    main()
