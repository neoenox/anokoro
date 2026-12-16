import json, pathlib
d=json.load(open('E:/syowa/anokoro/shorts-05/generation/prompts.json',encoding='utf-8'))
print('keys:',list(d.keys()))
k=list(d.keys())[0]
print('value type:',type(d[k]).__name__)
v=d[k]
if isinstance(v,dict):
    print('inner keys:',list(v.keys()))
    print('text:',str(v.get('text',''))[:200])
else:
    print('val:',str(v)[:200])
