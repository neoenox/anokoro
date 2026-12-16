# flow_prompts.md のコードブロック6件を c1.txt..c6.txt に抽出する
import pathlib
import re

src = pathlib.Path('E:/syowa/anokoro/shorts-17/generation/flow_prompts.md')
out = src.parent / 'prompts'
out.mkdir(parents=True, exist_ok=True)
blocks = re.findall(r'```text\n(.*?)```', src.read_text(encoding='utf-8'), re.S)
assert len(blocks) == 6, f'blocks={len(blocks)}'
for i, b in enumerate(blocks, 1):
    p = out / f'c{i}.txt'
    p.write_text(b.strip() + '\n', encoding='utf-8')
    print(p.name, len(b.strip()))
