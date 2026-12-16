import json, re, statistics
from datetime import datetime, timezone, timedelta
d = json.load(open('E:/syowa/anokoro/research/yt_search_raw.json', encoding='utf-8'))
v = [x for x in d['videos'] if re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', x['channelTitle']) and x.get('publishedAt') and x.get('viewCount') is not None]
buckets = [('0-5時',0,5),('6-11時',6,11),('12-17時',12,17),('18-20時',18,20),('21-23時',21,23)]
for name, lo, hi in buckets:
    sub = []
    for x in v:
        dt = datetime.strptime(x['publishedAt'], '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=timezone.utc).astimezone(timezone(timedelta(hours=9)))
        if lo <= dt.hour <= hi: sub.append(x['viewCount'])
    print(name, 'n=', len(sub), 'medianViews=', int(statistics.median(sub)) if sub else 0)
