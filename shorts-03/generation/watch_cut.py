# 使い方: python watch_cut.py <gen_job_id> <tag> [vlm_prompt_key]
# 生成完了を待ち -> segments/<tag>.mp4 保存 -> VLM QC投入 -> 結果を qc/<tag>_vlm.txt に保存
import json, urllib.request, pathlib, time, datetime, sys

TOKEN = pathlib.Path('E:/FreeVideo/runtime/FreeVideo-engine/agent/token').read_text().strip()
API = 'http://127.0.0.1:8188/freevideo/agent/v1'
ROOT = pathlib.Path('E:/syowa/anokoro/shorts-03/generation')

def call(method, path, body=None):
    req = urllib.request.Request(API + path,
        data=json.dumps(body).encode() if body is not None else None,
        headers={'Authorization': f'Bearer {TOKEN}', 'Content-Type': 'application/json'},
        method=method)
    return json.loads(urllib.request.urlopen(req, timeout=60).read())

def wait_job(jid, timeout_s=7200):
    t0 = time.time()
    while time.time() - t0 < timeout_s:
        j = call('GET', f'/jobs/{jid}')
        j = j.get('job', j)
        st = j.get('status')
        if st in ('succeeded', 'failed', 'cancelled'):
            return j
        time.sleep(30)
    return {'status': 'timeout'}

def download(url, dest):
    req = urllib.request.Request('http://127.0.0.1:8188' + url, headers={'Authorization': f'Bearer {TOKEN}'})
    dest.write_bytes(urllib.request.urlopen(req, timeout=300).read())

def main():
    gid, tag = sys.argv[1], sys.argv[2]
    print(f'[{tag}] waiting gen {gid}', flush=True)
    j = wait_job(gid)
    st = j.get('status')
    print(f'[{tag}] gen {st}', flush=True)
    if st != 'succeeded':
        print(json.dumps(j.get('result') or j.get('error'), ensure_ascii=False)[:300])
        return
    out = ROOT / 'segments' / f'{tag}.mp4'
    download(j['result']['video']['url'], out)
    print(f'[{tag}] saved {out}', flush=True)
    Q = ("Look at this video frame carefully. Answer in English, briefly: "
         "1) Is there ANY readable text, letters, numbers, signs, logos, brand names or watermarks visible? "
         "2) Describe the scene, clothing, bag, and any machines or shops. "
         "3) Any clearly modern objects (smartphone, tablet, modern car, digital signage, touchscreen)? "
         "4) Anything physically broken or distorted?")
    r = call('POST', '/jobs', {'kind': 'vlm', 'label': f'qc_{tag}',
             'questions': {'text': Q, 'images': [{'from_job': gid, 'frame': 2.5}]}})
    vj = r.get('job', r)
    vid = vj.get('id')
    print(f'[{tag}] vlm {vid}', flush=True)
    vj = wait_job(vid)
    if vj.get('status') == 'succeeded':
        res = vj.get('result') or {}
        ans = res.get('answer') or res.get('answers') or res
        qc = ROOT / 'qc' / f'{tag}_vlm.txt'
        qc.write_text(ans if isinstance(ans, str) else json.dumps(ans, ensure_ascii=False, indent=1), encoding='utf-8')
        print(f'[{tag}] QC saved {qc}', flush=True)
    else:
        print(f'[{tag}] vlm {vj.get("status")}', flush=True)

if __name__ == '__main__':
    main()
