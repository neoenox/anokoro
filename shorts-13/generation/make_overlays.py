# shorts-13 オーバーレイPNG生成（字幕は年号のみ＋エンド1行）
import pathlib

from PIL import Image, ImageDraw, ImageFont

OUT = pathlib.Path('E:/syowa/anokoro/shorts-13/generation/overlays')
OUT.mkdir(parents=True, exist_ok=True)
FB = 'C:/Windows/Fonts/YuGothB.ttc'
FM = 'C:/Windows/Fonts/YuGothM.ttc'
W, H = 1080, 1920


def canvas():
    return Image.new('RGBA', (W, H), (0, 0, 0, 0))


def fit_text(d, text, font_path, max_w, start_size, min_size=36):
    size = start_size
    while size >= min_size:
        f = ImageFont.truetype(font_path, size)
        bb = d.textbbox((0, 0), text, font=f, stroke_width=0)
        if bb[2] - bb[0] <= max_w:
            return f
        size -= 4
    return ImageFont.truetype(font_path, min_size)


def draw_centered(d, text, font, y, fill=(255, 255, 255, 255), stroke=8,
                  stroke_fill=(0, 0, 0, 200)):
    bb = d.textbbox((0, 0), text, font=font, stroke_width=stroke)
    tw = bb[2] - bb[0]
    d.text(((W - tw) / 2 - bb[0], y - bb[1]), text, font=font, fill=fill,
           stroke_width=stroke, stroke_fill=stroke_fill)
    return bb[3] - bb[1]


# 年号のみ（キーワードは入れない）
for name, year in (('era1985', '1985年'), ('era1995', '1995年'), ('era2005', '2005年')):
    im = canvas()
    d = ImageDraw.Draw(im)
    f = fit_text(d, year, FB, 920, 300)
    draw_centered(d, year, f, 300, stroke=9)
    im.save(OUT / f'{name}.png')

# エンド: チャンネル名 + 問いかけ1行
im = canvas()
d = ImageDraw.Draw(im)
f1 = fit_text(d, 'あのころ。', FB, 920, 150)
f2 = fit_text(d, 'あなたの「あのころ」は何年？', FM, 920, 62)
y = 1080
y += draw_centered(d, 'あのころ。', f1, y, stroke=8)
y += 50
draw_centered(d, 'あなたの「あのころ」は何年？', f2, y,
              fill=(255, 255, 255, 235), stroke=5)
im.save(OUT / 'ending.png')

print('wrote', len(list(OUT.glob('*.png'))), 'overlays')
