import sys, json, re, statistics
from datetime import datetime, timezone
from pathlib import Path
sys.path.insert(0,'E:/syowa/anokoro/scripts')
from yt_api_anokoro import service
yt = service()
ch = yt.channels().list(part='contentDetails', id='UCBQ8nx5q0_P9NrtStUkSTEg').execute()['items'][0]
up = ch['contentDetails']['relatedPlaylists']['uploads']
vids = []
token = None
while True:
    r = yt.playlistItems().list(part='snippet', playlistId=up, maxResults=50, pageToken=token).execute()
    for it in r.get('items',[]):
        vids.append({'videoId': it['snippet']['resourceId']['videoId'], 'title': it['snippet']['title'], 'publishedAt': it['snippet'].get('publishedAt','')})
    token = r.get('nextPageToken')
    if not token: break
print('uploads:', len(vids))
out = []
for i in range(0, len(vids), 50):
    chunk = vids[i:i+50]
    r = yt.videos().list(part='statistics,contentDetails', id=','.join(x['videoId'] for x in chunk)).execute()
    smap = {it['id']: it for it in r.get('items',[])}
    for x in chunk:
        s = smap.get(x['videoId'], {})
        st = s.get('statistics', {})
        dur = s.get('contentDetails',{}).get('duration','')
        m = re.match(r'PT(?:(\d+)M)?(?:(\d+)S)?', dur or '')
        sec = (int(m.group(1) or 0)*60 + int(m.group(2) or 0)) if m else None
        out.append({**x, 'views': int(st.get('viewCount',0)), 'likes': int(st['likeCount']) if 'likeCount' in st else None, 'durationSec': sec})
def theme(t):
    rules = [('行事', r'クリスマス|大晦日|お正月|初詣|バレンタイン|卒業|節分|成人式'), ('食・生活', r'台所|朝ごはん|給食|駄菓子|おせち|買い物|ご飯|パン|牛乳|食'), ('家電・連絡・遊び', r'電話|テレビ|ゲーム|こたつ'), ('屋外・季節', r'通学路|冬|雪|公園|放課後|夏休み|宿題'), ('室内・生活', r'教室|黒板|宿題')]
    for name, pat in rules:
        if re.search(pat, t): return name
    return 'その他'
for o in out: o['theme'] = theme(o['title'])
out.sort(key=lambda x: x['publishedAt'])
Path('E:/syowa/anokoro/research/own_channel_raw.json').write_text(json.dumps({'retrievedAt': datetime.now(timezone.utc).isoformat(), 'videos': out}, ensure_ascii=False, indent=1), encoding='utf-8')
from collections import defaultdict
g = defaultdict(list)
for o in out: g[o['theme']].append(o)
for name, xs in sorted(g.items()):
    rates = [x['likes']/x['views']*100 for x in xs if x['likes'] is not None and x['views']>0]
    print(f"THEME {name}: n={len(xs)} medianViews={int(statistics.median([x['views'] for x in xs]))} medianLikeRate={round(statistics.median(rates),2) if rates else None}%")
for o in out:
    print(o['publishedAt'][:10], o['views'], o['likes'], o['durationSec'], o['theme'], o['title'][:60])
