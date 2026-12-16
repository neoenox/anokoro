import json, re
from collections import defaultdict
d = json.load(open('E:/syowa/anokoro/research/yt_search_raw.json', encoding='utf-8'))
g = defaultdict(list)
for v in d['videos']:
    if re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', v['channelTitle']) and v.get('durationSec'):
        g[v['channelTitle']].append(v['durationSec'])
for name, ds in sorted(g.items(), key=lambda kv: -len(kv[1])):
    if len(ds) >= 3:
        short = sum(1 for x in ds if x <= 60)
        print(name, 'n=', len(ds), 'short<=60s=', short, 'share=', round(short/len(ds),2))
