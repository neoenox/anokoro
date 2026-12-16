import json, re, statistics, math
from collections import defaultdict
raw = json.load(open('E:/syowa/anokoro/research/yt_search_raw.json', encoding='utf-8'))
chans = raw.get('channels', {})
g = defaultdict(list)
names = {}
for v in raw['videos']:
    if re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', v.get('channelTitle','')) and v.get('viewCount') is not None:
        g[v['channelId']].append(v['viewCount'])
        names[v['channelId']] = v['channelTitle']
rows = []
for cid, views in g.items():
    if len(views) >= 2:
        subs = chans.get(cid, {}).get('subscriberCount')
        if subs:
            rows.append((statistics.median(views)/max(subs,1), int(statistics.median(views)), subs, len(views), names.get(cid,cid)))
rows.sort(reverse=True)
print('EFFICIENCY_TOP')
for ratio, med, subs, n, name in rows[:12]:
    print(f'{name} | n={n} | subs={subs} | medianViews={med} | ratio={ratio:.2f}')
xs = [math.log1p(r[2]) for r in rows]
ys = [math.log1p(r[1]) for r in rows]
mx, my = statistics.mean(xs), statistics.mean(ys)
corr = sum((x-mx)*(y-my) for x,y in zip(xs,ys)) / (math.sqrt(sum((x-mx)**2 for x in xs)) * math.sqrt(sum((y-my)**2 for y in ys)))
print('logSubs-logMedianViews corr=', round(corr,3), 'channels=', len(rows))
small = [r for r in rows if r[2] < 10000]
print('SMALL_CHANNELS_LT10K=', len(small))
for ratio, med, subs, n, name in sorted(small, reverse=True)[:8]:
    print('SMALL', name, 'subs=', subs, 'medianViews=', med, 'ratio=', round(ratio,2))
