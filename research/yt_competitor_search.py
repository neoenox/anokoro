import sys, json, re
from datetime import datetime, timezone
from pathlib import Path
sys.path.insert(0, 'E:/syowa/anokoro/scripts')
from yt_api_anokoro import service

OUT = Path('E:/syowa/anokoro/research/yt_search_raw.json')
QUERIES = [
    '1985年 2005年 比較',
    '昭和 平成 の違い ショート',
    '30年前の日本 比較',
    '懐かしい思い出 昭和 ショート',
    '1985 vs 2005 then and now',
    '1990s vs 2000s nostalgia',
]

def parse_dur(s):
    if not s: return None
    m = re.match(r'P(?:\d+D)?T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?', s)
    if not m: return None
    h, mi, sec = (int(x) if x else 0 for x in m.groups())
    return h*3600 + mi*60 + sec

yt = service()
found = {}
for q in QUERIES:
    r = yt.search().list(part='snippet', q=q, type='video', maxResults=25, relevanceLanguage='ja').execute()
    for it in r.get('items', []):
        vid = it['id'].get('videoId')
        if vid and vid not in found:
            found[vid] = {'videoId': vid, 'query': q, 'title': it['snippet'].get('title',''),
                          'channelId': it['snippet'].get('channelId',''), 'channelTitle': it['snippet'].get('channelTitle',''),
                          'publishedAt': it['snippet'].get('publishedAt','')}
print(f'search hits: {len(found)}')

vids = list(found)
stats = {}
for i in range(0, len(vids), 50):
    r = yt.videos().list(part='statistics,contentDetails', id=','.join(vids[i:i+50])).execute()
    for it in r.get('items', []):
        stats[it['id']] = {'viewCount': int(it['statistics'].get('viewCount',0)), 'likeCount': int(it['statistics'].get('likeCount',0)) if 'likeCount' in it['statistics'] else None,
                           'durationSec': parse_dur(it['contentDetails'].get('duration'))}
for vid, d in found.items():
    d.update(stats.get(vid, {}))

chan_ids = sorted({d['channelId'] for d in found.values() if d['channelId']})
chans = {}
for i in range(0, len(chan_ids), 50):
    r = yt.channels().list(part='statistics,snippet', id=','.join(chan_ids[i:i+50])).execute()
    for it in r.get('items', []):
        s = it['statistics']
        chans[it['id']] = {'title': it['snippet'].get('title',''), 'customUrl': it['snippet'].get('customUrl',''),
                           'subscriberCount': int(s['subscriberCount']) if 'subscriberCount' in s else None,
                           'viewCount': int(s.get('viewCount',0)), 'videoCount': int(s.get('videoCount',0))}
for d in found.values():
    d['channel'] = chans.get(d['channelId'], {})

shorts = [d for d in found.values() if (d.get('durationSec') or 999) <= 180]
shorts.sort(key=lambda d: -(d.get('viewCount') or 0))
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps({'retrievedAt': datetime.now(timezone.utc).isoformat(), 'queries': QUERIES, 'videos': shorts, 'channels': chans}, ensure_ascii=False, indent=1), encoding='utf-8')
print(f'shorts<=180s: {len(shorts)}  channels: {len(chans)}')
for d in shorts[:25]:
    c = d['channel']
    print(f"{d.get('viewCount')} views | {d.get('durationSec')}s | subs={c.get('subscriberCount')} | {d['channelTitle']} | {d['title'][:70]}")
