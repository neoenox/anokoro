
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

src = r"E:/syowa/anokoro/shorts-01/基準画像/1985_居間.jpg"
out_dir = r"E:/syowa/anokoro/channel"
import os
os.makedirs(out_dir, exist_ok=True)

font_path = "C:/Windows/Fonts/YuGothB.ttc"
font_path_l = "C:/Windows/Fonts/YuGothM.ttc"

def load_img(size):
    im = Image.open(src).convert("RGB")
    # cover resize
    iw, ih = im.size
    w, h = size
    scale = max(w/iw, h/ih)
    nw, nh = int(iw*scale), int(ih*scale)
    im = im.resize((nw, nh), Image.LANCZOS)
    left = (nw-w)//2
    top = (nh-h)//2
    return im.crop((left, top, left+w, top+h))

# Icon 800x800
icon = load_img((800,800)).filter(ImageFilter.GaussianBlur(2))
overlay = Image.new("RGBA", (800,800), (10,10,12,110))
icon = Image.alpha_composite(icon.convert("RGBA"), overlay)
d = ImageDraw.Draw(icon)
f1 = ImageFont.truetype(font_path, 150)
f2 = ImageFont.truetype(font_path_l, 34)
t1 = "あのころ。"
t2 = "もう一度、あの日の景色へ。"
bb = d.textbbox((0,0), t1, font=f1)
d.text(((800-(bb[2]-bb[0]))//2, 280), t1, font=f1, fill=(255,255,255,255), stroke_width=2, stroke_fill=(0,0,0,180))
bb2 = d.textbbox((0,0), t2, font=f2)
d.text(((800-(bb2[2]-bb2[0]))//2, 470), t2, font=f2, fill=(255,255,255,230))
icon.convert("RGB").save(out_dir + "/icon.png")

# Banner 2560x1440
banner = load_img((2560,1440)).filter(ImageFilter.GaussianBlur(3))
banner = ImageEnhance.Brightness(banner).enhance(0.75)
overlay = Image.new("RGBA", (2560,1440), (8,8,10,120))
banner = Image.alpha_composite(banner.convert("RGBA"), overlay)
d = ImageDraw.Draw(banner)
f1 = ImageFont.truetype(font_path, 230)
f2 = ImageFont.truetype(font_path_l, 70)
f3 = ImageFont.truetype(font_path_l, 52)
t1 = "あのころ。"
t2 = "もう一度、あの日の景色へ。"
t3 = "1985  /  1995  /  2005"
bb = d.textbbox((0,0), t1, font=f1)
d.text(((2560-(bb[2]-bb[0]))//2, 380), t1, font=f1, fill=(255,255,255,255), stroke_width=3, stroke_fill=(0,0,0,180))
bb2 = d.textbbox((0,0), t2, font=f2)
d.text(((2560-(bb2[2]-bb2[0]))//2, 700), t2, font=f2, fill=(255,255,255,235))
bb3 = d.textbbox((0,0), t3, font=f3)
d.text(((2560-(bb3[2]-bb3[0]))//2, 840), t3, font=f3, fill=(255,220,150,230))
banner.convert("RGB").save(out_dir + "/banner.png")
print("created", out_dir + "/icon.png", out_dir + "/banner.png")
