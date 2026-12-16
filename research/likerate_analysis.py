import json, re, statistics
d = json.load(open('E:/syowa/anokoro/research/yt_search_raw.json', encoding='utf-8'))
v = [x for x in d['videos'] if re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', x['channelTitle']) and x.get('viewCount') and x.get('likeCount') is not None]
buckets = [('<1万回',0,9999),('1万〜10万回',10000,99999),('10万〜100万回',100000,999999),('100万回以上',1000000,10**12)]
for name, lo, hi in buckets:
    sub = [x for x in v if lo <= x['viewCount'] <= hi and x['viewCount']>0]
    rates = [x['likeCount']/x['viewCount']*100 for x in sub if x['likeCount'] is not None]
    print(name, 'n=', len(sub), 'medianLikeRate%=', round(statistics.median(rates),3) if rates else None, 'p75LikeRate%=', round(sorted(rates)[int(len(rates)*0.75)] if rates else 0,3))
allrates = sorted([x['likeCount']/x['viewCount']*100 for x in v if x['viewCount']>0])
print('ALL medianLikeRate%=', round(statistics.median(allrates),3), 'n=', len(allrates))
