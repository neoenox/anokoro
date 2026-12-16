import sys, json
sys.path.insert(0,'E:/syowa/anokoro/scripts')
from yt_api_anokoro import service
raw = json.load(open('E:/syowa/anokoro/research/yt_search_raw.json', encoding='utf-8'))
want_names = ['わせだや','一分ルーム','マンナンしゃちょー','フクロウくん']
ids = ['53hxHXNX0wo','MqZexRh8n3Y','lrklWbsJZgc','7RmEhATTzKI']
for n in want_names:
    vs = [v for v in raw['videos'] if v['channelTitle']==n]
    vs.sort(key=lambda x: -(x.get('viewCount') or 0))
    if vs: ids.append(vs[0]['videoId'])
yt = service()
r = yt.videos().list(part='snippet,statistics,contentDetails', id=','.join(ids)).execute()
for it in r['items']:
    print(it['id'], '|', it['snippet']['channelTitle'], '| views=', it['statistics'].get('viewCount'), 'likes=', it['statistics'].get('likeCount'), '| dur=', it['contentDetails'].get('duration'))
    print('  title:', it['snippet']['title'][:90])
    print('  desc:', (it['snippet'].get('description') or '')[:300].replace(chr(10),' | '))
