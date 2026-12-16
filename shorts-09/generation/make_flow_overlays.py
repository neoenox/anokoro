# shorts-09 Flow テスト版 オーバーレイPNG生成（字幕）
# 元: shorts-03/generation/make_overlays.py と同スタイル（白文字＋黒縁取り / 1080x1920）
import pathlib

from PIL import Image, ImageDraw, ImageFont

OUT = pathlib.Path('E:/syowa/anokoro/shorts-09/generation/overlays')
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


def draw_centered(d, text, font, y, fill=(255, 255, 255, 255), stroke=6,
                  stroke_fill=(0, 0, 0, 200)):
    bb = d.textbbox((0, 0), text, font=font, stroke_width=stroke)
    tw = bb[2] - bb[0]
    d.text(((W - tw) / 2 - bb[0], y - bb[1]), text, font=font, fill=fill,
           stroke_width=stroke, stroke_fill=stroke_fill)
    return bb[3] - bb[1]


# --- 年代ラベル: 年 + キーワード ---
eras = [
    ('era1985', '1985年', '瓶牛乳と木の机'),
    ('era1995', '1995年', 'プラ容器と紙パック'),
    ('era2005', '2005年', '白いボードとトレイ'),
]
for name, year, kw in eras:
    im = canvas()
    d = ImageDraw.Draw(im)
    fy = fit_text(d, year, FB, 920, 300)
    fk = fit_text(d, kw, FM, 920, 84)
    y = 230
    y += draw_centered(d, year, fy, y, stroke=8)
    y += 60
    draw_centered(d, kw, fk, y, fill=(255, 255, 255, 235), stroke=5)
    im.save(OUT / f'{name}.png')

# --- エンド: チャンネル名 ---
im = canvas()
d = ImageDraw.Draw(im)
f1 = fit_text(d, 'あのころ。', FB, 920, 140)
f2 = fit_text(d, 'もう一度、あの日の景色へ。', FM, 920, 56)
y = 1150
y += draw_centered(d, 'あのころ。', f1, y, stroke=7)
y += 40
draw_centered(d, 'もう一度、あの日の景色へ。', f2, y,
              fill=(255, 255, 255, 230), stroke=4)
im.save(OUT / 'ending.png')

print('wrote', len(list(OUT.glob('*.png'))), 'overlays')
