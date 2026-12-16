import sys, json, re, math, statistics
sys.path.insert(0,'E:/syowa/anokoro/scripts')
from yt_api_anokoro import service
raw = json.load(open('E:/syowa/anokoro/research/yt_search_raw.json', encoding='utf-8'))
jp = [v for v in raw['videos'] if re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', v['channelTitle'])]
ids = [v['videoId'] for v in jp]
yt = service()
stats = {}
for i in range(0, len(ids), 50):
    r = yt.videos().list(part='statistics', id=','.join(ids[i:i+50])).execute()
    for it in r.get('items', []):
        s = it['statistics']
        stats[it['id']] = {'views': int(s.get('viewCount',0)), 'comments': int(s.get('commentCount',0)), 'likes': int(s['likeCount']) if 'likeCount' in s else None}
rows = []
for v in jp:
    s = stats.get(v['videoId'])
    if s: rows.append({**v, **s})
def med(xs): return int(statistics.median(xs)) if xs else 0
buckets = [('コメント0', lambda c: c==0), ('1〜100', lambda c: 1<=c<=100), ('101〜1000', lambda c: 101<=c<=1000), ('1001以上', lambda c: c>=1001)]
for name, f in buckets:
    sub = [r for r in rows if f(r['comments'])]
    print(name, 'n=', len(sub), 'medianViews=', med([r['views'] for r in sub]))
xs = [math.log1p(r['comments']) for r in rows]
ys = [math.log1p(r['views']) for r in rows]
mx, my = statistics.mean(xs), statistics.mean(ys)
cov = sum((x-mx)*(y-my) for x,y in zip(xs,ys))
corr = cov / (math.sqrt(sum((x-mx)**2 for x in xs)) * math.sqrt(sum((y-my)**2 for y in ys)))
print('log-log correlation(comments,views) =', round(corr,3), 'n=', len(rows))
top = sorted(rows, key=lambda r: -r['comments'])[:8]
for r in top: print('TOPC', r['comments'], r['views'], r['channelTitle'], r['title'][:50])
