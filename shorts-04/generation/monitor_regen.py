# shorts-04 再生成カット監視: map.json["regen"] の全カットを監視し、
# 完了次第 segments/cutN_r2.mp4 に保存 → VLM QC → qc/cutN_r2_vlm.txt
import json, pathlib, time, urllib.request, datetime

ROOT = pathlib.Path(__file__).resolve().parent
TOKEN = pathlib.Path('E:/FreeVideo/runtime/FreeVideo-engine/agent/token').read_text().strip()
API = 'http://127.0.0.1:8188/freevideo/agent/v1'
OUT = ROOT / 'segments'; QC = ROOT / 'qc'
LOG = ROOT / 'monitor_regen.log'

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

# 破綻検出を強化したQC質問（時間方向のアーティファクトも聞く）
VLM_Q = ("This is a single frame from an AI-generated video of a child on playground equipment "
         "(bars/ladder/slide). Answer in English, briefly: "
         "1) Is the child's body physically plausible — do arms, legs, hands connect correctly to the body? "
         "2) Does the child appear to pass THROUGH or intersect with the equipment bars/ladder/slide "
         "(impossible overlap, body clipping through metal or plastic)? "
         "3) Any extra limbs, fused fingers, distorted face, melted textures? "
         "4) Any readable text, logos, or clearly modern objects?")

def vlm_result_text(j):
    res = j.get('result') or {}
    ans = res.get('answer') or res.get('answers') or res
    return ans if isinstance(ans, str) else json.dumps(ans, ensure_ascii=False, indent=1)

def main():
    mapping = json.loads((ROOT / 'map.json').read_text(encoding='utf-8'))['regen']
    jobs = {int(c): v['id'] for c, v in mapping.items() if isinstance(v, dict) and v.get('id')}
    gen_done, vlm_pending = set(), {}
    log(f'start regen monitor: {sorted(jobs)}')
    while True:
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
                    dest = OUT / f'cut{cut}_r2.mp4'
                    download(j['result']['video']['url'], dest)
                    log(f'cut{cut}_r2 GEN DONE -> {dest.name}')
                    r = call('POST', '/jobs', {'kind': 'vlm', 'label': f'qc_cut{cut}_r2',
                             'questions': {'text': VLM_Q, 'images': [{'from_job': jid, 'frame': 2.5}]}})
                    vj = r.get('job', r)
                    vlm_pending[cut] = vj.get('id')
                    gen_done.add(cut)
                except Exception as e:
                    log(f'cut{cut}_r2 download/vlm error: {e}'); gen_done.add(cut)
            elif st in ('failed', 'cancelled'):
                log(f'cut{cut}_r2 GEN {st.upper()}'); gen_done.add(cut)
        for cut, vid in list(vlm_pending.items()):
            try:
                j = get_job(vid)
            except Exception as e:
                log(f'cut{cut}_r2 vlm poll error: {e}'); continue
            st = j.get('status')
            if st == 'succeeded':
                (QC / f'cut{cut}_r2_vlm.txt').write_text(vlm_result_text(j), encoding='utf-8')
                log(f'cut{cut}_r2 VLM DONE')
                vlm_pending.pop(cut)
            elif st in ('failed', 'cancelled'):
                log(f'cut{cut}_r2 VLM {st.upper()}'); vlm_pending.pop(cut)
        if len(gen_done) == len(jobs) and not vlm_pending:
            log('ALL DONE'); break
        time.sleep(30)

if __name__ == '__main__':
    main()
