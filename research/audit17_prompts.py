from pathlib import Path
p = Path('E:/syowa/anokoro/shorts-17/generation/flow_prompts.md')
txt = p.read_text(encoding='utf-8')
low = txt.lower()
required = ['9:16','360p','8 seconds','no steam','silent','no text','no logos']
print('cuts=', txt.count('## Cut '))
for r in required:
    print(r, 'count=', low.count(r.lower()))
print('mirror_mentions=', [l.strip()[:160] for l in txt.splitlines() if 'mirror' in l.lower()])
print('fogged_mentions=', txt.lower().count('fogged'))
print('fluorescent_mentions=', [l.strip()[:160] for l in txt.splitlines() if 'fluorescent' in l.lower()])
print('common_facility_count=', txt.count('cream-colored square ceramic'))
