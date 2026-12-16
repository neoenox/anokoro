# shorts-XX/generation/monitor.py — map_r5.json の全カットを監視し、
# 完了次第 segments/cutN.mp4 に保存 → VLM QC を投入 → 結果を qc/cutN_vlm.txt に保存
# 使い方: python monitor.py   （generation/ ディレクトリで実行）
import json, pathlib, time, urllib.request, datetime, sys

ROOT = pathlib.Path(__file__).resolve().parent
TOKEN = pathlib.Path('E:/FreeVideo/runtime/FreeVideo-engine/agent/token').read_text().strip()
API = 'http://127.0.0.1:8188/freevideo/agent/v1'
OUT = ROOT / 'segments'; OUT.mkdir(exist_ok=True)
QC = ROOT / 'qc'; QC.mkdir(exist_ok=True)
LOG = ROOT / 'monitor.log'

def log(msg):
    line = datetime.datetime.now().isoformat(timespec='seconds') + ' ' + msg
    print(line, flush=True)
    with LOG.open('a', encoding='utf-8') as f:
        f.write(line + '\n')

def call(method, path, body=None, timeout=60):
    req = urllib.request.Request(API + path,
        data=json.dumps(body).encode() if body is not None else None,
        headers={'Authorization': f'Bearer {TOKEN}', 'Content-Type': 'application/json'},
        method=method)
    return json.loads(urllib.request.urlopen(req, timeout=timeout).read())

def get_job(jid):
    j = call('GET', f'/jobs/{jid}')
    return j.get('job', j)

def download(url, dest):
    req = urllib.request.Request('http://127.0.0.1:8188' + url, headers={'Authorization': f'Bearer {TOKEN}'})
    with urllib.request.urlopen(req, timeout=600) as r, dest.open('wb') as f:
        while True:
            chunk = r.read(1 << 20)
            if not chunk: break
            f.write(chunk)

VLM_Q = ("Look at this video frame carefully. Answer in English, briefly: "
         "1) Is there ANY readable text, letters, numbers, signs, logos, brand names or watermarks visible? "
         "2) Describe the scene, clothing, and objects on the desk (computer, monitor type, phone, printer). "
         "3) Any clearly modern objects (smartphone, tablet, laptop, flat modern monitor in 1985/1995 scenes, digital signage)? "
         "4) Anything physically broken or distorted — extra limbs, merged fingers, floating objects, objects passing through the body?")

def vlm_result_text(j):
    res = j.get('result') or {}
    ans = res.get('answer') or res.get('answers') or res
    return ans if isinstance(ans, str) else json.dumps(ans, ensure_ascii=False, indent=1)

def main():
    mapping = json.loads((ROOT / 'map_r5.json').read_text(encoding='utf-8'))
    jobs = {}
    for cut, v in mapping.items():
        jid = v.get('id') if isinstance(v, dict) else v
        if jid:
            jobs[int(cut)] = jid
    gen_done, vlm_pending, state = set(), {}, {}
    log(f'start: {len(jobs)} cuts')
    while True:
        # 1) 生成ジョブの監視
        for cut, jid in jobs.items():
            if cut in gen_done:
                continue
            try:
                j = get_job(jid)
            except Exception as e:
                log(f'cut{cut} poll error: {e}'); continue
            st = j.get('status')
            if st == 'succeeded':
                try:
                    dest = OUT / (f'cut{cut}_' + ('r2' if cut == 3 else 'r5') + '.mp4')
                    download(j['result']['video']['url'], dest)
                    log(f'cut{cut} GEN DONE -> {dest.name}')
                    # VLM QC投入
                    r = call('POST', '/jobs', {'kind': 'vlm', 'label': f'qc_cut{cut}_r2',
                             'questions': {'text': VLM_Q, 'images': [{'from_job': jid, 'frame': 2.5}]}})
                    vj = r.get('job', r)
                    vlm_pending[cut] = vj.get('id')
                    gen_done.add(cut)
                except Exception as e:
                    log(f'cut{cut} download/vlm-submit error: {e}')
                    state[cut] = {'error': str(e)}; gen_done.add(cut)
            elif st in ('failed', 'cancelled'):
                log(f'cut{cut} GEN {st.upper()}')
                state[cut] = {'error': st}; gen_done.add(cut)
        # 2) VLMジョブの監視
        for cut, vid in list(vlm_pending.items()):
            try:
                j = get_job(vid)
            except Exception as e:
                log(f'cut{cut} vlm poll error: {e}'); continue
            st = j.get('status')
            if st == 'succeeded':
                (QC / (f'cut{cut}_' + ('r2' if cut == 3 else 'r5') + '_vlm.txt')).write_text(vlm_result_text(j), encoding='utf-8')
                log(f'cut{cut} VLM DONE')
                vlm_pending.pop(cut)
            elif st in ('failed', 'cancelled'):
                log(f'cut{cut} VLM {st.upper()}')
                vlm_pending.pop(cut)
        # 3) 状態保存
        (ROOT / 'status.json').write_text(json.dumps(
            {str(c): state.get(c, {'status': 'pending'}) for c in jobs},
            ensure_ascii=False, indent=1), encoding='utf-8')
        if len(gen_done) == len(jobs) and not vlm_pending:
            log('ALL DONE'); break
        time.sleep(30)

if __name__ == '__main__':
    main()
