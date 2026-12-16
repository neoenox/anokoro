# dashboard.py — FreeVideoジョブ状況を status.json に30秒ごと集約
# 使い方: python tools/dashboard.py   （常駐。Ctrl+Cで停止）
import json, pathlib, time, urllib.request, datetime

API = 'http://127.0.0.1:8188/freevideo/agent/v1'
TOKEN = pathlib.Path('E:/FreeVideo/runtime/FreeVideo-engine/agent/token').read_text().strip()
OUT = pathlib.Path('E:/syowa/anokoro/dashboard/status.json')

def call(path, timeout=30):
    req = urllib.request.Request(API + path, headers={'Authorization': f'Bearer {TOKEN}'})
    return json.loads(urllib.request.urlopen(req, timeout=timeout).read())

def main():
    while True:
        try:
            jobs = call('/jobs?limit=40')
            items = jobs.get('jobs', jobs if isinstance(jobs, list) else [])
            rows = []
            for j in items[:40]:
                rows.append({
                    'time': j.get('created_at') or j.get('createdAt') or '',
                    'kind': j.get('kind', ''),
                    'label': j.get('label', ''),
                    'status': j.get('status', ''),
                })
            data = {'updated': datetime.datetime.now().isoformat(timespec='seconds'), 'jobs': rows}
        except Exception as e:
            data = {'updated': datetime.datetime.now().isoformat(timespec='seconds'),
                    'error': str(e), 'jobs': []}
        OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding='utf-8')
        time.sleep(30)

if __name__ == '__main__':
    main()
