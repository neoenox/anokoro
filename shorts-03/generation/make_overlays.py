# shorts-03 オーバーレイPNG生成: opening / era1985 / era1995 / era2005 / note
from PIL import Image, ImageDraw, ImageFont
import pathlib

OUT = pathlib.Path('E:/syowa/anokoro/shorts-03/generation/overlays')
OUT.mkdir(parents=True, exist_ok=True)
FB = 'C:/Windows/Fonts/YuGothB.ttc'   # Bold
FM = 'C:/Windows/Fonts/YuGothM.ttc'   # Medium
W, H = 1080, 1920

def canvas():
    return Image.new('RGBA', (W, H), (0, 0, 0, 0))

def fit_text(d, text, font_path, max_w, start_size, min_size=40):
    size = start_size
    while size >= min_size:
        f = ImageFont.truetype(font_path, size)
        bb = d.textbbox((0, 0), text, font=f, stroke_width=0)
        if bb[2] - bb[0] <= max_w:
            return f
        size -= 4
    return ImageFont.truetype(font_path, min_size)

def draw_centered(d, text, font, y, fill=(255, 255, 255, 255), stroke=6, stroke_fill=(0, 0, 0, 200)):
    bb = d.textbbox((0, 0), text, font=font, stroke_width=stroke)
    tw = bb[2] - bb[0]
    d.text(((W - tw) / 2 - bb[0], y - bb[1]), text, font=font, fill=fill,
           stroke_width=stroke, stroke_fill=stroke_fill)
    return bb[3] - bb[1]

# --- opening: 0-2s theme ---
im = canvas(); d = ImageDraw.Draw(im)
f1 = fit_text(d, '1985・1995・2005年', FB, 920, 96)
f2 = fit_text(d, '放課後、家に帰るまで', FB, 920, 120)
y = 560
y += draw_centered(d, '1985・1995・2005年', f1, y)
y += 30
draw_centered(d, '放課後、家に帰るまで', f2, y)
im.save(OUT / 'opening.png')

# --- era overlays: year big + keyword ---
eras = [
    ('era1985', '1985年', 'ランドセルと駄菓子'),
    ('era1995', '1995年', 'リュックと自動販売機'),
    ('era2005', '2005年', '携帯電話と玄関'),
]
for name, year, kw in eras:
    im = canvas(); d = ImageDraw.Draw(im)
    fy = fit_text(d, year, FB, 920, 300)
    fk = fit_text(d, kw, FM, 920, 84)
    y = 400
    y += draw_centered(d, year, fy, y, stroke=8)
    y += 60
    draw_centered(d, kw, fk, y, fill=(255, 255, 255, 235), stroke=5)
    im.save(OUT / f'{name}.png')

# --- note: end credit-ish note, bottom ---
im = canvas(); d = ImageDraw.Draw(im)
fn = fit_text(d, '※一部資料は原文未確認', FM, 920, 44)
draw_centered(d, '※一部資料は原文未確認', fn, 1540, fill=(255, 255, 255, 220), stroke=3)
im.save(OUT / 'note.png')

for p in sorted(OUT.glob('*.png')):
    print(p.name, Image.open(p).size)
