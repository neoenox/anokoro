"""YouTube Data API helper for あのころ。 (channel UCBQ8nx5q0_P9NrtStUkSTEg)."""
import json, sys
from pathlib import Path

R = Path('E:/syowa/anokoro')
CLIENT = Path('E:/rekishikaisetu-honnoji/secrets/client_secret.json')
TOKEN = R / 'secrets' / 'token.json'
CHANNEL_ID = 'UCBQ8nx5q0_P9NrtStUkSTEg'
SCOPES = ['https://www.googleapis.com/auth/youtube.upload',
          'https://www.googleapis.com/auth/youtube.force-ssl']

def creds():
    from google.oauth2.credentials import Credentials
    from google.auth.transport.requests import Request
    c = Credentials.from_authorized_user_file(str(TOKEN), SCOPES) if TOKEN.exists() else None
    if c and c.expired and c.refresh_token:
        c.refresh(Request())
        TOKEN.parent.mkdir(parents=True, exist_ok=True)
        TOKEN.write_text(c.to_json(), encoding='utf8')
    if not c or not c.valid:
        sys.exit('未認証です。先に: python yt_api_anokoro.py auth')
    return c

def service():
    from googleapiclient.discovery import build
    return build('youtube', 'v3', credentials=creds())

def cmd_auth():
    from google_auth_oauthlib.flow import InstalledAppFlow
    flow = InstalledAppFlow.from_client_secrets_file(str(CLIENT), SCOPES)
    c = flow.run_local_server(port=0, prompt='consent',
        authorization_prompt_message='ブラウザで「あのころ。」を管理する Google アカウント（gemienox003@gmail.com）を選んで承認してください')
    TOKEN.parent.mkdir(parents=True, exist_ok=True)
    TOKEN.write_text(c.to_json(), encoding='utf8')
    cmd_whoami()

def cmd_whoami():
    yt = service()
    items = yt.channels().list(part='id,snippet', mine=True).execute().get('items', [])
    for it in items:
        print(it['id'], it['snippet']['title'])
    if not any(it['id'] == CHANNEL_ID for it in items):
        print('!! あのころ。(%s) ではありません。auth をやり直してください' % CHANNEL_ID)

def cmd_upload(video, meta_path):
    from googleapiclient.http import MediaFileUpload
    meta = json.loads(Path(meta_path).read_text(encoding='utf8'))
    yt = service()
    body = {
        'snippet': {
            'title': meta['title'],
            'description': meta['description'],
            'tags': meta.get('tags', []),
            'categoryId': meta.get('categoryId', '24'),
        },
        'status': {
            'privacyStatus': 'private',
            'selfDeclaredMadeForKids': False,
        },
    }
    if meta.get('publish_at'):
        body['status']['publishAt'] = meta['publish_at']
    if meta.get('contains_synthetic_media'):
        body['status']['containsSyntheticMedia'] = True
    media = MediaFileUpload(str(video), chunksize=8*1024*1024, resumable=True)
    req = yt.videos().insert(part='snippet,status', body=body, media_body=media, notifySubscribers=True)
    resp = req.execute()
    print(json.dumps(resp, ensure_ascii=False, indent=2))

def cmd_list():
    yt = service()
    r = yt.search().list(part='id,snippet', forMine=True, type='video', maxResults=20, order='date').execute()
    for it in r.get('items', []):
        print(it['id']['videoId'], it['snippet']['title'])

def cmd_schedule(video_id, publish_at):
    yt = service()
    body = {'id': video_id, 'status': {'privacyStatus': 'private', 'publishAt': publish_at}}
    resp = yt.videos().update(part='status', body=body).execute()
    print(json.dumps({'id': resp['id'], 'privacyStatus': resp['status']['privacyStatus'],
                      'publishAt': resp['status'].get('publishAt')}, ensure_ascii=False))

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'auth': cmd_auth()
    elif cmd == 'whoami': cmd_whoami()
    elif cmd == 'upload': cmd_upload(sys.argv[2], sys.argv[3])
    elif cmd == 'schedule': cmd_schedule(sys.argv[2], sys.argv[3])
    elif cmd == 'list': cmd_list()
    else: print('usage: auth | whoami | upload <video> <meta.json> | schedule <video_id> <publish_at ISO8601> | list')