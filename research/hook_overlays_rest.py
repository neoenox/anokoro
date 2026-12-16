from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
root = Path('E:/syowa/anokoro')
FB='C:/Windows/Fonts/YuGothB.ttc'; W,H=1080,1920
texts = {
 23:'夕方の丸いポスト',
 24:'玄関の升と鬼の面',
 25:'義理チョコの箱の山',
 26:'振袖の後ろ姿の朝',
 27:'ランドセルの卒業の日',
 28:'夕方の電話ボックス',
 29:'桜の下の竹馬',
 30:'節分の翌朝の玄関',
 31:'夕方の雪道の足跡',
 32:'きな粉揚げパンの日',
}
for n, text in texts.items():
    out = root/f'shorts-{n}/generation/overlays_hook'
    out.mkdir(parents=True, exist_ok=True)
    im = Image.new('RGBA',(W,H),(0,0,0,0)); d = ImageDraw.Draw(im)
    size = 96
    f = ImageFont.truetype(FB, size)
    while size > 48:
        bb = d.textbbox((0,0), text, font=f, stroke_width=8)
        if bb[2]-bb[0] <= 980: break
        size -= 6; f = ImageFont.truetype(FB, size)
    bb = d.textbbox((0,0), text, font=f, stroke_width=8)
    x = (W-(bb[2]-bb[0]))/2-bb[0]; y = 110-bb[1]
    d.text((x,y), text, font=f, fill=(255,255,255,255), stroke_width=8, stroke_fill=(0,0,0,200))
    im.save(out/'hook_title.png')
    print('hook', n, text, 'fontSize=', size)
