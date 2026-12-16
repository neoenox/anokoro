import json, pathlib
d=json.load(open('E:/syowa/anokoro/shorts-05/generation/prompts.json',encoding='utf-8'))
base=pathlib.Path('E:/syowa/anokoro/shorts-05/generation/regen')
base.mkdir(exist_ok=True)
# Problem cuts with person disappearing/switching: 2,3,4,8
for n in [2,3,4,8]:
    t=d['cut%d'%n]
    # simplify action to low motion
    import re
    t=re.sub(r'ACTION: [^.]+[.]', 'ACTION: The child sits still at the desk, both feet on the floor, no standing up, no walking, no sudden movement.', t, count=1)
    t=t.replace('No readable text. No brand logos.', 'No readable text. No brand logos. No text on book pages. No TV logos. No air conditioner. No modern electronics.')
    (base/f'cut{n}_regen.txt').write_text(t,encoding='utf-8')
    print('cut',n,'written',len(t))
