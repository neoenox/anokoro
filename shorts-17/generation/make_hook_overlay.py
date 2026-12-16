# shorts-17 実験B フックオーバーレイPNG生成（冒頭2秒のみ・承認文案）
import pathlib

from PIL import Image, ImageDraw, ImageFont

OUT = pathlib.Path('E:/syowa/anokoro/shorts-17/generation/overlays_hook')
OUT.mkdir(parents=True, exist_ok=True)
FB = 'C:/Windows/Fonts/YuGothB.ttc'
W, H = 1080, 1920
TEXT = '瓶牛乳と番台のある風景'


def fit_text(d, text, font_path, max_w, start_size, min_size=36):
    size = start_size
    while size >= min_size:
        f = ImageFont.truetype(font_path, size)
        bb = d.textbbox((0, 0), text, font=f, stroke_width=0)
        if bb[2] - bb[0] <= max_w:
            return f
        size -= 4
    return ImageFont.truetype(font_path, min_size)


im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(im)
f = fit_text(d, TEXT, FB, 920, 120)
bb = d.textbbox((0, 0), TEXT, font=f, stroke_width=8)
tw = bb[2] - bb[0]
d.text(((W - tw) / 2 - bb[0], 140 - bb[1]), TEXT, font=f,
       fill=(255, 255, 255, 255), stroke_width=8, stroke_fill=(0, 0, 0, 200))
im.save(OUT / 'hook_title.png')
print('wrote hook_title.png text=', TEXT)
