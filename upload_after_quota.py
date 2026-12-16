"""17:00 JST クォータリセット後のアップロード処理（準備のみ、実行は手動）"""
import sys, json, pathlib, shutil
sys.path.insert(0,'E:/syowa/anokoro/scripts')
import yt_api_anokoro as y
from googleapiclient.http import MediaFileUpload

BASE=pathlib.Path('E:/syowa/anokoro')
TEMP=pathlib.Path('C:/Users/neoen/AppData/Local/Temp')

def upload(d, final_name, temp_name):
    video=BASE/d/final_name
    meta_path=BASE/d/'upload_meta.json'
    shutil.copy(video, TEMP/temp_name)
    meta=json.loads(meta_path.read_text(encoding='utf-8'))
    yt=y.service()
    body={'snippet':{'title':meta['title'],'description':meta['description'],
                     'tags':meta.get('tags',[]),'categoryId':meta.get('categoryId','24')},
          'status':{'privacyStatus':'private','selfDeclaredMadeForKids':False}}
    if meta.get('contains_synthetic_media'): body['status']['containsSyntheticMedia']=True
    media=MediaFileUpload(str(TEMP/temp_name),chunksize=8*1024*1024,resumable=True)
    resp=yt.videos().insert(part='snippet,status',body=body,media_body=media).execute()
    vid=resp['id']
    meta['video_id']=vid; meta['uploaded_at']='2026-12-07'
    json.dump(meta,meta_path.open('w',encoding='utf-8'),ensure_ascii=False,indent=2)
    print('uploaded',d,vid)
    return vid

def cancel_publish(vid):
    yt=y.service()
    yt.videos().update(part='status',body={'id':vid,'status':{'privacyStatus':'private','publishAt':None}}).execute()
    print('cancelled publish',vid)

def schedule(vid,iso):
    yt=y.service()
    yt.videos().update(part='status',body={'id':vid,'status':{'privacyStatus':'private','publishAt':iso}}).execute()
    print('scheduled',vid,iso)

if __name__=='__main__':
    print('prepared. run after 17:00 JST.')
    print('1) upload shorts-07 -> schedule 2026-12-15T21:00:00+09:00')
    print('2) upload shorts-04 v5 -> cancel wuxFSbQ_nEU -> schedule 2026-12-09T21:00:00+09:00')
    print('3) upload shorts-05 v4 -> cancel 7wvpyiqLR4A -> schedule 2026-12-11T21:00:00+09:00')
