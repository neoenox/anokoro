import json
s=open('E:/syowa/anokoro/shorts-01/out_en/inner_text.json',encoding='utf-8').read()
d=json.loads(s)
val=d['value']
open('E:/syowa/anokoro/shorts-01/out_en/review_google_raw.txt','w',encoding='utf-8').write(val)
print('written', len(val))
