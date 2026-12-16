import sys
sys.path.insert(0,'E:/syowa/anokoro/scripts')
from yt_api_anokoro import service
yt = service()
for vid, name in [('DKJdpKY9E4Q','Unknown World'), ('7RmEhATTzKI','AI KINEMA'), ('PmSLXU7VeWM','Tokyo Time-Travel AI')]:
    print('===', name, vid)
    try:
        r = yt.commentThreads().list(part='snippet', videoId=vid, order='relevance', maxResults=12).execute()
        for it in r.get('items', []):
            c = it['snippet']['topLevelComment']['snippet']
            txt = (c.get('textDisplay') or '').replace('\n',' / ')
            print(f"- likes={c.get('likeCount')} | {txt[:140]}")
    except Exception as e:
        print('ERROR', str(e)[:200])
