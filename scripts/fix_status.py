import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from yt_api_anokoro import service
yt = service()
body = {
  'id': 'swJptCdcgLM',
  'status': {
    'privacyStatus': 'private',
    'publishAt': '2026-12-04T21:00:00+09:00',
    'selfDeclaredMadeForKids': False,
    'containsSyntheticMedia': True,
    'embeddable': True,
    'publicStatsViewable': True,
  }
}
yt.videos().update(part='status', body=body).execute()
r = yt.videos().list(part='snippet,status', id='swJptCdcgLM').execute()
Path('E:/syowa/anokoro/shorts-02/verify_video.json').write_text(json.dumps(r, ensure_ascii=False, indent=2), encoding='utf-8')
print('STATUS_FIXED')