from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
root=Path('E:/syowa/anokoro')
out=root/'shorts-17/generation/overlays_hook'
out.mkdir(parents=True, exist_ok=True)
W,H=1080,1920
im=Image.new('RGBA',(W,H),(0,0,0,0))
d=ImageDraw.Draw(im)
text='湯気の向こうの銭湯'
font_path='C:/Windows/Fonts/YuGothB.ttc'
size=96
f=ImageFont.truetype(font_path,size)
bb=d.textbbox((0,0),text,font=f,stroke_width=8)
tw=bb[2]-bb[0]
x=(W-tw)/2-bb[0]
y=110-bb[1]
d.text((x,y),text,font=f,fill=(255,255,255,255),stroke_width=8,stroke_fill=(0,0,0,200))
im.save(out/'hook_title.png')
print('hook_overlay', out/'hook_title.png', im.size)
for n in range(17,33):
    base=root/f'shorts-{n}'
    md=list(base.glob('*.md')) if base.exists() else []
    prompts=base/'generation/flow_prompts.md'
    cuts=-1
    steam_ok=False
    if prompts.exists():
        txt=prompts.read_text(encoding='utf-8')
        cuts=txt.count('## Cut ')
        steam_ok='no steam' in txt.lower()
    print(f'shorts-{n}: instruction_md={len(md)} prompts={prompts.exists()} cuts={cuts} no_steam={steam_ok}')
