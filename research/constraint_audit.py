from pathlib import Path
root = Path('E:/syowa/anokoro')
required = ['9:16','360p','8 seconds','no steam','silent']
soft = ['no text','no logos']
issues=[]
for n in range(17,33):
    p = root/f'shorts-{n}/generation/flow_prompts.md'
    if not p.exists():
        issues.append(f'shorts-{n}: missing prompts')
        continue
    txt = p.read_text(encoding='utf-8')
    low = txt.lower()
    cuts = txt.count('## Cut ')
    missing = [r for r in required if r.lower() not in low]
    soft_missing = [r for r in soft if r not in low]
    if missing or soft_missing or cuts != 6:
        issues.append(f'shorts-{n}: cuts={cuts} missing={missing} soft_missing={soft_missing}')
    else:
        print(f'shorts-{n}: OK cuts=6 required=all soft=all')
print('ISSUES:', issues if issues else 'none')
# hook overlay bbox check for shorts-17
from PIL import Image
im = Image.open(root/'shorts-17/generation/overlays_hook/hook_title.png')
alpha = im.getchannel('A')
print('hook17 size=', im.size, 'alpha_bbox=', alpha.getbbox())
