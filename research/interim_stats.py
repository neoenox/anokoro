import sys
sys.path.insert(0, 'E:/syowa/anokoro/scripts')
from yt_api_anokoro import service
yt = service()
ids = 'OqTgaVPIyZY,pgdLwHQ4gqM,9M_eCzV-5ME'
r = yt.videos().list(part='statistics', id=ids).execute()
for it in r.get('items', []):
    s = it['statistics']
    print(it['id'], '| views=', s.get('viewCount'), '| likes=', s.get('likeCount'), '| comments=', s.get('commentCount'))
