from pathlib import Path
import re
root = Path('E:/syowa/anokoro/research')
notes = (root/'competitor-notes.md').read_text(encoding='utf-8')
strat = (root/'strategy.md').read_text(encoding='utf-8')
print('notes_chars=', len(notes), 'notes_lines=', notes.count(chr(10))+1)
print('notes_channel_urls=', len(re.findall(r'youtube\.com/@', notes)))
print('notes_source_urls=', len(re.findall(r'https://', notes)))
print('strategy_chars=', len(strat), 'strategy_lines=', strat.count(chr(10))+1)
for h in ['ポジショニング','テーマカレンダー','KPI','制作効率化','実験計画']:
    print('strategy_has', h, h in strat)
for kw in ['中央値','フィード','いいね率','コメント']:
    print('notes_has', kw, kw in notes)
