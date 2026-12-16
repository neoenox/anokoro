import json, re, statistics
from datetime import datetime, timezone, timedelta
d = json.load(open('E:/syowa/anokoro/research/yt_search_raw.json', encoding='utf-8'))
v = [x for x in d['videos'] if re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', x['channelTitle']) and x.get('publishedAt') and x.get('viewCount') is not None]
wd = ['月','火','水','木','金','土','日']
groups = {i: [] for i in range(7)}
for x in v:
    dt = datetime.strptime(x['publishedAt'], '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=timezone.utc).astimezone(timezone(timedelta(hours=9)))
    groups[dt.weekday()].append(x['viewCount'])
for i, name in enumerate(wd):
    xs = groups[i]
    print(name, 'n=', len(xs), 'medianViews=', int(statistics.median(xs)) if xs else 0)
