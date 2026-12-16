import json, re, statistics
d = json.load(open('E:/syowa/anokoro/research/yt_search_raw.json', encoding='utf-8'))
v = [x for x in d['videos'] if re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', x['channelTitle']) and x.get('viewCount') and x.get('likeCount') is not None and x.get('durationSec')]
buckets = [('〜25秒',0,25),('26〜40秒',26,40),('41〜60秒',41,60),('61秒以上',61,99999)]
for name, lo, hi in buckets:
    sub = [x for x in v if lo <= x['durationSec'] <= hi]
    rates = [x['likeCount']/x['viewCount']*100 for x in sub]
    print(name, 'n=', len(sub), 'medianViews=', int(statistics.median([x['viewCount'] for x in sub] or [0])), 'medianLikeRate%=', round(statistics.median(rates),3) if rates else None)
