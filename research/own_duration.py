import json, statistics
d = json.load(open('E:/syowa/anokoro/research/own_channel_raw.json', encoding='utf-8'))
v = [x for x in d['videos'] if x.get('views',0) > 0 and x.get('durationSec')]
buckets = [('〜30秒',0,30),('31〜40秒',31,40),('41秒以上',41,9999)]
for name, lo, hi in buckets:
    sub = [x for x in v if lo <= x['durationSec'] <= hi]
    rates = [x['likes']/x['views']*100 for x in sub if x.get('likes') is not None and x['views']>0]
    print(name, 'n=', len(sub), 'medianViews=', int(statistics.median([x['views'] for x in sub] or [0])), 'medianLikeRate%=', round(statistics.median(rates),3) if rates else None)
print('public_total=', len(v))
