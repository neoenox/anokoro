import json, pathlib
base=pathlib.Path('E:/syowa/anokoro')
updates={
 'shorts-07':'ゲーム・遊びの30年｜1985・1995・2005年の変化｜あのころ。',
 'shorts-04':'同じ公園なのに全く違う？1985・1995・2005年の放課後を比較｜あのころ。',
 'shorts-05':'1985年と2005年で「夏休みの宿題」が別世界すぎた｜あのころ。',
 'shorts-06':'家電からケータイへ。1985・1995・2005年の「連絡手段」｜あのころ。'
}
for d,t in updates.items():
    m=base/d/'upload_meta.json'
    if not m.exists(): continue
    j=json.load(open(m,encoding='utf-8'))
    j['title']=t
    json.dump(j,open(m,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
    print(d,'title updated')
