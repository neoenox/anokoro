import sys, json, re, math, statistics
sys.path.insert(0,'E:/syowa/anokoro/scripts')
from yt_api_anokoro import service
raw = json.load(open('E:/syowa/anokoro/research/yt_search_raw.json', encoding='utf-8'))
jp = [v for v in raw['videos'] if re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', v['channelTitle']) and v.get('viewCount') is not None]
xs = [len(v['title']) for v in jp]
ys = [math.log1p(v['viewCount']) for v in jp]
mx, my = statistics.mean(xs), statistics.mean(ys)
corr = sum((x-mx)*(y-my) for x,y in zip(xs,ys)) / (math.sqrt(sum((x-mx)**2 for x in xs)) * math.sqrt(sum((y-my)**2 for y in ys)))
for lo,hi,label in [(0,20,'<=20字'),(21,30,'21-30字'),(31,40,'31-40字'),(41,999,'41字以上')]:
    sub=[v for v in jp if lo<=len(v['title'])<=hi]
    print(label, 'n=',len(sub), 'medianViews=', int(statistics.median([x['viewCount'] for x in sub] or [0])))
print('titleLen-logViews corr=', round(corr,3), 'n=', len(jp))
yt = service()
for q in ['桜 開花 通学路 昭和', 'ランドセル 購入 時期 1月 2月', 'お彼岸 墓参り 思い出']:
    print('=== QUERY:', q)
    r = yt.search().list(part='snippet', q=q, type='video', maxResults=8, relevanceLanguage='ja').execute()
    ids=[it['id']['videoId'] for it in r.get('items',[]) if it['id'].get('videoId')]
    if not ids: continue
    v = yt.videos().list(part='statistics', id=','.join(ids)).execute()
    smap={it['id']: it['statistics'].get('viewCount') for it in v.get('items',[])}
    for it in r.get('items',[]):
        vid=it['id'].get('videoId')
        print(vid, '| views=', smap.get(vid), '|', it['snippet']['channelTitle'], '|', it['snippet']['title'][:55])
