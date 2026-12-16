from PIL import Image, ImageDraw
from pathlib import Path
d = Path(r"E:\syowa\anokoro\shorts-05\review")
specs = [
    ("sheet_00_15_10.000s.png", (350, 1350, 1000, 2050), "10s_hands"),
    ("sheet_16_27_18.000s.png", (350, 1250, 1100, 1800), "18s_hands"),
    ("sheet_28_37_29.000s.png", (380, 1100, 1050, 1700), "29s_phone_hands"),
]
imgs = []
for fn, box, label in specs:
    im = Image.open(d / fn).convert("RGB").crop(box)
    im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
    imgs.append((im, label))
w = max(i.width for i, _ in imgs)
h = sum(i.height + 40 for i, _ in imgs)
out = Image.new("RGB", (w, h), (15, 15, 15))
dr = ImageDraw.Draw(out)
y = 0
for im, label in imgs:
    dr.text((10, y + 8), label, fill=(255, 255, 0))
    out.paste(im, (0, y + 40))
    y += im.height + 40
p = d / "hands_zoom.png"
out.save(p)
print(p, out.size)
