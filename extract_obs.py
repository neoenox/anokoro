import re
s=open('E:/syowa/anokoro/shorts-01/out_en/sync3.json',encoding='utf-8',errors='ignore').read()
m=re.search(r'"observation_id":\s*"([^"]+)"', s)
print(m.group(1) if m else 'NONE')
