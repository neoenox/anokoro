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
resp = yt.videos().update(part='status', body=body).execute()
print(json.dumps(resp.get('status', {}), ensure_ascii=False, indent=2))