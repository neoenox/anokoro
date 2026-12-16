import sys
sys.path.insert(0,'E:/syowa/anokoro/scripts')
from yt_api_anokoro import service
yt = service()
for q in ['入学式 懐かしい 昭和 平成', '新学期 ランドセル 一年生 思い出', '桜 通学路 春 昭和']:
    print('=== QUERY:', q)
    r = yt.search().list(part='snippet', q=q, type='video', maxResults=10, relevanceLanguage='ja').execute()
    ids=[it['id']['videoId'] for it in r.get('items',[]) if it['id'].get('videoId')]
    if not ids: continue
    v = yt.videos().list(part='statistics,contentDetails', id=','.join(ids)).execute()
    smap={it['id']: it for it in v.get('items',[])}
    for it in r.get('items',[]):
        vid=it['id'].get('videoId'); s=smap.get(vid,{}); st=s.get('statistics',{})
        print(vid,'| views=',st.get('viewCount'),'| dur=',s.get('contentDetails',{}).get('duration'),'|',it['snippet']['channelTitle'],'|',it['snippet']['title'][:60])
