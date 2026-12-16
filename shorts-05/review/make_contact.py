from PIL import Image, ImageDraw
from pathlib import Path
import re
d = Path(r"E:\syowa\anokoro\shorts-05\review")
for grp in ["sheet_00_15", "sheet_16_27", "sheet_28_37"]:
    files = sorted(d.glob(grp + "_*.png"), key=lambda p: float(re.search(r"([0-9.]+)s", p.stem).group(1)))
    cw, ch = 270, 480
    cols = 4
    rows = (len(files) + cols - 1) // cols
    sheet = Image.new("RGB", (cw * cols, (ch + 28) * rows), (20, 20, 20))
    dr = ImageDraw.Draw(sheet)
    for i, p in enumerate(files):
        im = Image.open(p).convert("RGB")
        im.thumbnail((cw, ch))
        x = (i % cols) * cw
        y = (i // cols) * (ch + 28)
        sheet.paste(im, (x, y + 28))
        dr.text((x + 6, y + 6), p.stem.split("_")[-1], fill=(255, 255, 0))
    out = d / (grp + "_contact.png")
    sheet.save(out)
    print(out, sheet.size, len(files))
