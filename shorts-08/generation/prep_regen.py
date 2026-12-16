import json, pathlib, re
base=pathlib.Path('E:/syowa/anokoro/shorts-08/generation')
d=json.load(open(base/'prompts.json',encoding='utf-8'))
regen=base/'regen'; regen.mkdir(exist_ok=True)
extra = (' No signs in the frame. No shop name, no banner, no poster, no awning text, no price tag, '
         'no receipt, no QR code, no readable text of any kind. The camera faces a plain blank wall '
         'or a corner of the room; commercial storefronts and their signs are outside the frame. '
         'Plain unbranded objects only.')
for item in d:
    n=item['cut']
    if n not in [1,4,5,6,7,8]: continue
    t=item['text']
    t=t.replace('No readable text, no brand logos, no modern objects, no sudden changes, no spoken words.',
                'No readable text, no brand logos, no modern objects, no sudden changes, no spoken words.'+extra)
    t=re.sub(r', with a paper sign[^.]*\.', '.', t)
    t=re.sub(r' with bright fluorescent lighting[^.]*\.', '.', t)
    (regen/f'cut{n}_regen.txt').write_text(t,encoding='utf-8')
    print('cut',n,'written',len(t))
