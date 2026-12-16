import json, pathlib
d=json.load(open('E:/syowa/anokoro/shorts-04/generation/prompts.json',encoding='utf-8'))
print('count:',len(d))
print('keys:',[p.get('cut') for p in d] if isinstance(d,list) else list(d.keys()))
