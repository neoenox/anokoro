import sys
sys.path.insert(0,'E:/syowa/anokoro/scripts')
from yt_api_anokoro import service
yt = service()
vid = 'P22jLKmcwbA'
print('=== フクロウくん', vid)
r = yt.commentThreads().list(part='snippet', videoId=vid, order='relevance', maxResults=15).execute()
for it in r.get('items', []):
    c = it['snippet']['topLevelComment']['snippet']
    txt = (c.get('textDisplay') or '').replace('\n',' / ')
    print(f"- likes={c.get('likeCount')} | {txt[:150]}")
