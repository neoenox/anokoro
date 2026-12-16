import sys, json
sys.path.insert(0,'E:/syowa/anokoro/scripts')
from yt_api_anokoro import service
raw = json.load(open('E:/syowa/anokoro/research/own_channel_raw.json', encoding='utf-8'))
target = [v for v in raw['videos'] if v.get('views',0) > 0 and v.get('publishedAt','') <= '2026-12-16']
print('targets:', len(target))
yt = service()
ids = [v['videoId'] for v in target]
stats = {}
for i in range(0, len(ids), 50):
    r = yt.videos().list(part='statistics', id=','.join(ids[i:i+50])).execute()
    for it in r.get('items', []):
        s = it['statistics']
        stats[it['id']] = {'views': int(s.get('viewCount',0)), 'likes': int(s['likeCount']) if 'likeCount' in s else None, 'comments': int(s.get('commentCount',0))}
for v in target:
    s = stats.get(v['videoId'], {})
    views = s.get('views', v.get('views',0)); comments = s.get('comments',0); likes = s.get('likes')
    per1k = round(comments/views*1000,2) if views else 0
    print(v['publishedAt'][:10], '| views=', views, '| likes=', likes, '| comments=', comments, '| com/1k=', per1k, '|', v['title'][:55])
