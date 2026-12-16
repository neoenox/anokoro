"""shorts-04 を v5 に差し替える（REPLACE_SHORT4.md の手順を1コマンド化）。

既定はドライラン。実行するときだけ --execute を付ける。

  1) 公園の午後_完成版_v5.mp4 を private でアップロード（upload_meta.json の
     publish_at = 2026-12-09T21:00:00+09:00 がそのまま予約になる）
  2) 旧動画 wuxFSbQ_nEU の予約を解除（publishAt なし・private のまま）
  3) upload_meta.json の video_id を新 ID に更新
  4) videos().list で新動画の privacy / publishAt を確認して表示

注意: YouTube Data API の 1日あたりアップロード枠を1本消費する。
      旧動画は削除しない（履歴保持のため予約解除のみ）。
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from yt_api_anokoro import service  # noqa: E402

ROOT = Path('E:/syowa/anokoro/shorts-04')
VIDEO = ROOT / '公園の午後_完成版_v5.mp4'
META = ROOT / 'upload_meta.json'
OLD_ID = 'wuxFSbQ_nEU'


def main(execute: bool) -> None:
    meta = json.loads(META.read_text(encoding='utf8'))
    if not VIDEO.exists():
        sys.exit(f'動画がありません: {VIDEO}')
    print(f'新規 : {VIDEO.name} ({VIDEO.stat().st_size / 1e6:.1f} MB)')
    print(f'予約 : {meta.get("publish_at")}')
    print(f'旧ID : {meta.get("video_id", OLD_ID)} -> 予約解除')
    if not execute:
        print('DRY RUN（実行するには --execute）')
        return

    yt = service()
    from googleapiclient.http import MediaFileUpload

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
            'publishAt': meta['publish_at'],
        },
    }
    if meta.get('contains_synthetic_media'):
        body['status']['containsSyntheticMedia'] = True

    req = yt.videos().insert(
        part='snippet,status', body=body,
        media_body=MediaFileUpload(str(VIDEO), chunksize=8 * 1024 * 1024, resumable=True),
        notifySubscribers=False,
    )
    resp = req.execute()
    new_id = resp['id']
    print(f'uploaded: {new_id}')

    old = yt.videos().update(
        part='status',
        body={'id': OLD_ID, 'status': {'privacyStatus': 'private'}},
    ).execute()
    print(f'old cancel: {old["id"]} privacy={old["status"]["privacyStatus"]} publishAt={old["status"].get("publishAt")}')

    meta['video_id'] = new_id
    meta['uploaded_at'] = '2026-12-09'
    meta['_note'] = (meta.get('_note', '') + ' / 2026-12-09 v5差し替え').strip(' /')
    META.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + '\n', encoding='utf8')

    check = yt.videos().list(part='id,snippet,status', id=new_id).execute()['items'][0]
    st = check['status']
    print(f'new: {new_id} privacy={st.get("privacyStatus")} publishAt={st.get("publishAt")} title={check["snippet"]["title"]}')


if __name__ == '__main__':
    main('--execute' in sys.argv)
