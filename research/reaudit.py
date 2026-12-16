from pathlib import Path
import re
root = Path('E:/syowa/anokoro')
files = ['research/competitor-notes.md','research/strategy.md','research/completion-audit.md','research/own-channel-stats.md','research/credit-plan.md','research/calendar-fill.md','research/calendar-march.md','research/calendar-april.md','research/hook-experiment.md','research/hook-telop-drafts.md','research/api-judgment-plan.md','research/generation-readiness.md','VIDEO_WORKFLOW.md']
for f in files:
    p = root/f
    if p.exists():
        txt = p.read_text(encoding='utf-8')
        print(f, 'lines=', txt.count(chr(10))+1, 'chars=', len(txt))
    else:
        print(f, 'MISSING')
notes = (root/'research/competitor-notes.md').read_text(encoding='utf-8')
print('notes_channel_urls=', len(re.findall(r'youtube\.com/@', notes)))
print('notes_source_urls=', len(re.findall(r'https://', notes)))
bad=[]
for n in range(17,33):
    base = root/f'shorts-{n}'
    checks = {
      'instruction': len(list(base.glob('*.md')))>=1,
      'prompts': (base/'generation/flow_prompts.md').exists(),
      'overlays4': len(list((base/'generation/overlays').glob('*.png')))>=4 if (base/'generation/overlays').exists() else False,
      'build': (base/f'generation/build_flow{n}.sh').exists(),
      'hookbuild': (base/f'generation/build_flow{n}_hook.sh').exists(),
      'hookoverlay': (base/'generation/overlays_hook/hook_title.png').exists(),
    }
    miss=[k for k,v in checks.items() if not v]
    if miss: bad.append((n,miss))
print('pack_missing=', bad if bad else 'none')
print('packs_checked=16')
