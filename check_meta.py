import json, pathlib
# shorts-07 meta already created. Prepare descriptions that follow Ask Studio title hooks
base=pathlib.Path('E:/syowa/anokoro')
for d in ['shorts-07','shorts-04','shorts-05']:
    m=base/d/'upload_meta.json'
    if not m.exists():
        print(d,'no meta'); continue
    j=json.load(open(m,encoding='utf-8'))
    print(d,'title:',j.get('title'),'| id:',j.get('video_id','(none)'),'| publish:',j.get('publish_at','(none)'))
