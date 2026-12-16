import sys, statistics
from datetime import datetime
sys.path.insert(0,'E:/syowa/anokoro/scripts')
from yt_api_anokoro import service
yt = service()
handles = ['@heisei_revengers','@Unknown_World_2xxx','@AIkinema','@koto_chan','@TokyoTimeTravelAI']
raw = __import__('json').load(open('E:/syowa/anokoro/research/yt_search_raw.json', encoding='utf-8'))
extra = {}
for name in ['わせだや','一分ルーム','マンナンしゃちょー','フクロウくん']:
    for v in raw['videos']:
        if v['channelTitle'] == name:
            extra[name] = v['channelId']; break
def cadence(cid, label):
    try:
        ch = yt.channels().list(part='contentDetails', id=cid).execute()['items'][0]
        up = ch['contentDetails']['relatedPlaylists']['uploads']
        dates = []
        token = None
        while len(dates) < 30:
            r = yt.playlistItems().list(part='snippet', playlistId=up, maxResults=50, pageToken=token).execute()
            for it in r.get('items', []):
                dates.append(it['snippet'].get('publishedAt'))
            token = r.get('nextPageToken')
            if not token: break
        ds = sorted([datetime.strptime(d, '%Y-%m-%dT%H:%M:%SZ') for d in dates if d][-30:])
        gaps = [(b-a).total_seconds()/86400 for a,b in zip(ds, ds[1:])]
        print(label, '| videosSampled=', len(ds), '| medianGapDays=', round(statistics.median(gaps),1) if gaps else None, '| meanGapDays=', round(statistics.mean(gaps),1) if gaps else None)
    except Exception as e:
        print(label, 'ERROR', str(e)[:160])
for h in handles:
    try:
        cid = yt.channels().list(part='id', forHandle=h).execute()['items'][0]['id']
        cadence(cid, h)
    except Exception as e:
        print(h, 'HANDLE-ERROR', str(e)[:160])
for name, cid in extra.items():
    cadence(cid, name)
