"""アップロードを再開可能チャンク＋検証付きで実行するヘルパー.

yt_api_anokoro.py upload がソケットタイムアウトで中断し、長さ0（P0D）の
動画が残ることがある（2026-12-09 shorts-08 で発生）。
このスクリプトはチャンク送信を自前で回し、完了後に contentDetails.duration を
確認して PT0S / P0D なら削除して再試行する。

使い方:
    python upload_verify.py <video.mp4> <meta.json> [--schedule 2026-12-19T12:00:00Z]
"""
import importlib.util as _u
import json
import sys
import time
from pathlib import Path

from googleapiclient.http import MediaFileUpload

_spec = _u.spec_from_file_location('yt_api_anokoro', Path(__file__).with_name('yt_api_anokoro.py'))
_m = _u.module_from_spec(_spec)
_spec.loader.exec_module(_m)

CHUNK = 4 * 1024 * 1024
MAX_ATTEMPTS = 3


def upload_once(yt, video: Path, meta: dict) -> str:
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
    if meta.get('contains_synthetic_media'):
        body['status']['containsSyntheticMedia'] = True

    media = MediaFileUpload(str(video), chunksize=CHUNK, resumable=True)
    req = yt.videos().insert(part='snippet,status', body=body, media_body=media,
                             notifySubscribers=True)
    response = None
    while response is None:
        # ソケットの書き込みタイムアウトはここで握って再開する
        for _ in range(5):
            try:
                status, response = req.next_chunk()
                break
            except (TimeoutError, OSError) as e:
                print('retry chunk:', type(e).__name__, flush=True)
                time.sleep(2)
        else:
            raise RuntimeError('chunk upload failed repeatedly')
    return response['id']


def check_duration(yt, vid: str) -> tuple[str, str, str]:
    """(duration, uploadStatus, processingStatus)。直後は P0D/processing が正常。"""
    r = yt.videos().list(part='contentDetails,status,processingDetails', id=vid).execute()
    if not r['items']:
        return 'MISSING', 'notfound', 'notfound'
    it = r['items'][0]
    proc = it.get('processingDetails', {}).get('processingStatus', 'n/a')
    return it['contentDetails']['duration'], it['status']['uploadStatus'], proc


def wait_processed(yt, vid: str, tries: int = 24, delay: int = 5) -> tuple[str, str, str]:
    dur, up, proc = check_duration(yt, vid)
    for _ in range(tries):
        if dur not in ('PT0S', 'P0D', 'MISSING') and proc != 'processing':
            break
        if up == 'failed' or proc in ('failed', 'terminated'):
            break
        time.sleep(delay)
        dur, up, proc = check_duration(yt, vid)
    return dur, up, proc


def main() -> None:
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    video = Path(sys.argv[1])
    if not video.is_file():
        sys.exit(f'video not found: {video}')
    try:
        meta = json.loads(Path(sys.argv[2]).read_text(encoding='utf8'))
    except (OSError, json.JSONDecodeError) as e:
        sys.exit(f'meta json unreadable: {e}')
    schedule = None
    if '--schedule' in sys.argv:
        _i = sys.argv.index('--schedule')
        if _i + 1 < len(sys.argv):
            schedule = sys.argv[_i + 1]

    yt = _m.service()
    vid = None
    for attempt in range(1, MAX_ATTEMPTS + 1):
        print(f'attempt {attempt}: {video.name} ({video.stat().st_size} bytes)', flush=True)
        vid = upload_once(yt, video, meta)
        dur, up, proc = wait_processed(yt, vid)
        print('uploaded', vid, 'duration', dur, 'upload', up, 'processing', proc, flush=True)
        if dur not in ('PT0S', 'P0D', 'MISSING') or proc not in ('failed', 'terminated'):
            break
        print('broken upload -> delete and retry', flush=True)
        yt.videos().delete(id=vid).execute()
        vid = None
        time.sleep(3)

    if vid is None:
        sys.exit('upload failed')

    if schedule:
        yt.videos().update(part='status', body={
            'id': vid,
            'status': {'privacyStatus': 'private', 'publishAt': schedule},
        }).execute()
        print('scheduled', vid, schedule)

    print('video_id', vid)
    print('url', f'https://www.youtube.com/watch?v={vid}')


if __name__ == '__main__':
    main()
