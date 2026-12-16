import sys
sys.path.insert(0,'E:/syowa/anokoro/scripts')
from yt_api_anokoro import service
yt = service()
for q in ['公衆電話ボックス 懐かしい テレカ', '駄菓子屋 放課後 夕方 平成', '冷蔵庫の中身 昭和 平成 違い']:
    print('=== QUERY:', q)
    r = yt.search().list(part='snippet', q=q, type='video', maxResults=10, relevanceLanguage='ja').execute()
    ids = [it['id']['videoId'] for it in r.get('items',[]) if it['id'].get('videoId')]
    if not ids: continue
    v = yt.videos().list(part='statistics,contentDetails', id=','.join(ids)).execute()
    smap = {it['id']: it for it in v.get('items',[])}
    for it in r.get('items',[]):
        vid = it['id'].get('videoId'); s = smap.get(vid, {}); st = s.get('statistics', {})
        print(vid, '| views=', st.get('viewCount'), '| dur=', s.get('contentDetails',{}).get('duration'), '|', it['snippet']['channelTitle'], '|', it['snippet']['title'][:60])
