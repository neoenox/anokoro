"""FreeVideo Agent API クライアント（あのころ。制作用）

使い方:
  python fv.py submit <prompt.txt|-> <label> [--seed N] [--seconds 5.0] [--width 544] [--height 960]
  python fv.py watch  <job_id> <out.mp4> [--qc]
  python fv.py status <job_id>
  python fv.py jobs [n]

submit はジョブを投入して job_id を表示。watch は完了までポーリング→DL→(--qcでVLM検査)。
トークンは E:\\FreeVideo\\runtime\\FreeVideo-engine\\agent\\token を自動で読む。
"""
import argparse, json, pathlib, sys, time, urllib.request, urllib.error, datetime

API = 'http://127.0.0.1:8188/freevideo/agent/v1'
TOKEN_PATH = pathlib.Path('E:/FreeVideo/runtime/FreeVideo-engine/agent/token')

def token():
    return TOKEN_PATH.read_text().strip()

def call(method, path, body=None, timeout=60):
    req = urllib.request.Request(API + path,
        data=json.dumps(body).encode() if body is not None else None,
        headers={'Authorization': f'Bearer {token()}', 'Content-Type': 'application/json'},
        method=method)
    return json.loads(urllib.request.urlopen(req, timeout=timeout).read())

def wait_job(jid, timeout_s=7200, poll=30):
    t0 = time.time()
    while time.time() - t0 < timeout_s:
        j = call('GET', f'/jobs/{jid}')
        j = j.get('job', j)
        if j.get('status') in ('succeeded', 'failed', 'cancelled'):
            return j
        time.sleep(poll)
    return {'status': 'timeout'}

def submit(args):
    src = pathlib.Path(args.prompt)
    text = sys.stdin.read() if str(args.prompt) == '-' else src.read_text(encoding='utf-8')
    body = {'kind': 'generate', 'label': args.label, 'prompt': text,
            'width': args.width, 'height': args.height,
            'seconds': args.seconds, 'quality': args.quality}
    if args.seed is not None:
        body['seed'] = args.seed
    r = call('POST', '/jobs', body)
    j = r.get('job', r)
    print(json.dumps({'id': j.get('id'), 'status': j.get('status'),
                      'ahead': (j.get('queue') or {}).get('ahead')}, ensure_ascii=False))

def download(url, dest):
    req = urllib.request.Request('http://127.0.0.1:8188' + url,
        headers={'Authorization': f'Bearer {token()}'})
    dest.write_bytes(urllib.request.urlopen(req, timeout=600).read())

VLM_Q = ("Look at this video frame carefully. Answer in English, briefly: "
         "1) Is there ANY readable text, letters, numbers, signs, logos, brand names or watermarks visible? "
         "2) Describe the scene, clothing, bag, and any machines or shops. "
         "3) Any clearly modern objects (smartphone, tablet, modern car, digital signage, touchscreen)? "
         "4) Anything physically broken or distorted?")

def watch(args):
    j = wait_job(args.job_id)
    st = j.get('status')
    print(f'gen status: {st}', flush=True)
    if st != 'succeeded':
        print(json.dumps(j.get('result') or j.get('error'), ensure_ascii=False)[:500])
        sys.exit(1)
    out = pathlib.Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    download(j['result']['video']['url'], out)
    print(f'saved: {out}', flush=True)
    if args.qc:
        r = call('POST', '/jobs', {'kind': 'vlm', 'label': f'qc_{args.label or out.stem}',
                 'questions': {'text': VLM_Q, 'images': [{'from_job': args.job_id, 'frame': args.qc_at}]}})
        vj = r.get('job', r)
        vid = vj.get('id')
        print(f'vlm job: {vid}', flush=True)
        vj = wait_job(vid, timeout_s=7200)
        if vj.get('status') == 'succeeded':
            res = vj.get('result') or {}
            ans = res.get('answer') or res.get('answers') or res
            qc = out.with_suffix('') .parent / 'qc' / f'{out.stem}_vlm.txt'
            qc.parent.mkdir(exist_ok=True)
            qc.write_text(ans if isinstance(ans, str) else json.dumps(ans, ensure_ascii=False, indent=1), encoding='utf-8')
            print(f'qc saved: {qc}', flush=True)
            print(ans if isinstance(ans, str) else json.dumps(ans, ensure_ascii=False)[:2000])
        else:
            print(f'vlm status: {vj.get("status")}', flush=True)

def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    s = sub.add_parser('submit'); s.add_argument('prompt'); s.add_argument('label')
    s.add_argument('--seed', type=int); s.add_argument('--seconds', type=float, default=5.0)
    s.add_argument('--width', type=int, default=544); s.add_argument('--height', type=int, default=960)
    s.add_argument('--quality', default='light')
    w = sub.add_parser('watch'); w.add_argument('job_id'); w.add_argument('out')
    w.add_argument('--qc', action='store_true'); w.add_argument('--qc-at', type=float, default=2.5)
    w.add_argument('--label', default=None)
    st = sub.add_parser('status'); st.add_argument('job_id')
    jb = sub.add_parser('jobs'); jb.add_argument('n', type=int, nargs='?', default=10)
    a = ap.parse_args()
    if a.cmd == 'submit': submit(a)
    elif a.cmd == 'watch': watch(a)
    elif a.cmd == 'status':
        j = call('GET', f'/jobs/{a.job_id}'); j = j.get('job', j)
        print(json.dumps({'status': j.get('status'), 'progress': j.get('progress'),
                          'queue': j.get('queue'), 'waiting_for': j.get('waiting_for')}, ensure_ascii=False))
    elif a.cmd == 'jobs':
        r = call('GET', '/jobs')
        for j in r.get('jobs', [])[:a.n]:
            print(j.get('created_at'), j.get('kind'), j.get('status'), j.get('label'), j.get('id'))

if __name__ == '__main__':
    main()
