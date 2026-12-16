# VLM QCジョブの結果を qc/cutN_vlm.txt に保存する（map_vlm.json を読む）
import json, pathlib, time, urllib.request, datetime

ROOT = pathlib.Path('E:/syowa/anokoro/shorts-03/generation')
TOKEN = pathlib.Path('E:/FreeVideo/runtime/FreeVideo-engine/agent/token').read_text().strip()
API = 'http://127.0.0.1:8188/freevideo/agent/v1'
QC = ROOT / 'qc'; QC.mkdir(exist_ok=True)
LOG = ROOT / 'monitor.log'

def log(msg):
    line = datetime.datetime.now().isoformat(timespec='seconds') + ' ' + msg
    print(line, flush=True)
    with LOG.open('a', encoding='utf-8') as f:
        f.write(line + '\n')

def get(path):
    req = urllib.request.Request(API + path, headers={'Authorization': f'Bearer {TOKEN}'})
    return json.loads(urllib.request.urlopen(req, timeout=60).read())

def extract_answer(j):
    r = j.get('result') or {}
    # vlm result shape unknown; dump everything useful
    for key in ('answer', 'text', 'response', 'answers', 'output'):
        if key in r:
            return r[key]
    return r

def main():
    mapping = json.loads((ROOT / 'map_vlm.json').read_text(encoding='utf-8'))
    pending = {int(k): v['id'] if isinstance(v, dict) else v for k, v in mapping.items()}
    done = set()
    log(f'vlm-qc start: {len(pending)}')
    while pending:
        for cut, jid in list(pending.items()):
            if cut in done:
                continue
            try:
                j = get(f'/jobs/{jid}')
            except Exception as e:
                log(f'cut{cut} vlm poll error: {e}')
                continue
            st = j.get('status')
            if st == 'succeeded':
                ans = extract_answer(j)
                (QC / f'cut{cut}_vlm.txt').write_text(
                    ans if isinstance(ans, str) else json.dumps(ans, ensure_ascii=False, indent=1),
                    encoding='utf-8')
                log(f'cut{cut} VLM done')
                done.add(cut); pending.pop(cut)
            elif st in ('failed', 'cancelled'):
                log(f'cut{cut} VLM {st}')
                done.add(cut); pending.pop(cut)
        if pending:
            time.sleep(30)
    log('VLM QC ALL DONE')

if __name__ == '__main__':
    main()
