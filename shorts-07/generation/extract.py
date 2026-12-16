import json, pathlib
d=json.load(open('E:/syowa/anokoro/shorts-07/generation/prompts.json',encoding='utf-8'))
for p in d:
    fname = 'E:/syowa/anokoro/shorts-07/generation/prompt_cut%d.txt' % p['cut']
    pathlib.Path(fname).write_text(p['text'],encoding='utf-8')
print('extracted', len(d), 'prompts')
