from PIL import Image, ImageDraw, ImageFont
import pathlib
OUT=pathlib.Path('E:/syowa/anokoro/shorts-08/generation/overlays')
OUT.mkdir(parents=True,exist_ok=True)
FB='C:/Windows/Fonts/YuGothB.ttc'; FM='C:/Windows/Fonts/YuGothM.ttc'
W,H=1080,1920
def canvas(): return Image.new('RGBA',(W,H),(0,0,0,0))
def fit(d,text,fp,max_w,start,min_s=40):
    s=start
    while s>=min_s:
        f=ImageFont.truetype(fp,s); bb=d.textbbox((0,0),text,font=f,stroke_width=0)
        if bb[2]-bb[0]<=max_w: return f
        s-=4
    return ImageFont.truetype(fp,min_s)
def dc(d,text,f,y,fill=(255,255,255,255),stroke=6):
    bb=d.textbbox((0,0),text,font=f,stroke_width=stroke); tw=bb[2]-bb[0]
    d.text(((W-tw)/2-bb[0],y-bb[1]),text,font=f,fill=fill,stroke_width=stroke,stroke_fill=(0,0,0,200))
    return bb[3]-bb[1]
im=canvas(); d=ImageDraw.Draw(im)
y=560; y+=dc(d,'1985・1995・2005年',fit(d,'1985・1995・2005年',FB,920,96),y); y+=30
dc(d,'買い物・お金',fit(d,'買い物・お金',FB,920,120),y)
im.save(OUT/'opening.png')
eras=[('era1985','1985年','10円玉と駄菓子屋'),('era1995','1995年','コンビニとテレカ'),('era2005','2005年','ICカードとお財布')]
for name,year,kw in eras:
    im=canvas(); d=ImageDraw.Draw(im)
    y=400; y+=dc(d,year,fit(d,year,FB,920,300),y,stroke=8); y+=60
    dc(d,kw,fit(d,kw,FM,920,84),y,fill=(255,255,255,235),stroke=5)
    im.save(OUT/f'{name}.png')
for p in sorted(OUT.glob('*.png')): print(p.name, Image.open(p).size)
