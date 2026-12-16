import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from yt_api_anokoro import service
yt = service()
r = yt.videos().list(part='snippet,status,processingDetails', id='swJptCdcgLM').execute()
out = Path('E:/syowa/anokoro/shorts-02/verify_video.json')
out.write_text(json.dumps(r, ensure_ascii=False, indent=2), encoding='utf-8')
print('WROTE', out)