from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
root = Path('E:/syowa/anokoro')
FB='C:/Windows/Fonts/YuGothB.ttc'; FM='C:/Windows/Fonts/YuGothM.ttc'; W,H=1080,1920
def fit(d,text,path,max_w,start,min_size=36):
    s=start
    while s>=min_size:
        f=ImageFont.truetype(path,s)
        bb=d.textbbox((0,0),text,font=f,stroke_width=0)
        if bb[2]-bb[0]<=max_w: return f
        s-=4
    return ImageFont.truetype(path,min_size)
def centered(d,text,font,y,fill=(255,255,255,255),stroke=8,sfill=(0,0,0,200)):
    bb=d.textbbox((0,0),text,font=font,stroke_width=stroke); tw=bb[2]-bb[0]
    d.text(((W-tw)/2-bb[0], y-bb[1]), text, font=font, fill=fill, stroke_width=stroke, stroke_fill=sfill)
    return bb[3]-bb[1]
def make_overlays(outdir):
    outdir.mkdir(parents=True, exist_ok=True)
    for name,year in (('era1985','1985年'),('era1995','1995年'),('era2005','2005年')):
        im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
        centered(d,year,fit(d,year,FB,920,300),300,stroke=9); im.save(outdir/f'{name}.png')
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    y=1080; y+=centered(d,'あのころ。',fit(d,'あのころ。',FB,920,150),y,stroke=8); y+=50
    centered(d,'あなたの「あのころ」は何年？',fit(d,'あなたの「あのころ」は何年？',FM,920,62),y,fill=(255,255,255,235),stroke=5)
    im.save(outdir/'ending.png')
titles = {
 19:'受験の朝。1985・1995・2005年の試験会場',
 20:'児童館の夕方。1985・1995・2005年の放課後',
 21:'雪の日の朝。1985・1995・2005年の玄関',
 22:'布団に入る前の静かな夜',
 23:'郵便ポストの夕方。1985・1995・2005年の手紙',
 24:'節分の豆まき。1985・1995・2005年の鬼',
 25:'バレンタインのチョコ。義理チョコの30年',
 27:'卒業の日の教室。1985・1995・2005年のランドセル',
 28:'公衆電話ボックスの夕方。1985・1995・2005年の待ち合わせ',
 29:'春休みの児童館。1985・1995・2005年の外遊び',
 30:'節分の翌朝。1985・1995・2005年の片付け',
 31:'雪の帰り道。1985・1995・2005年の夕方',
 32:'揚げパンの日。1985・1995・2005年の給食',
}
tmpl = (root/'shorts-17/generation/build_flow17.sh').read_text(encoding='utf-8')
for n,title in titles.items():
    gen = root/f'shorts-{n}/generation'
    make_overlays(gen/'overlays')
    s = tmpl.replace('# shorts-17「銭湯とお風呂上がりの牛乳」 Flow 6カット(360p) → 1080x1920 / 27秒\n#   flow17_v1_subs.mp4 : 字幕あり（年号のみ＋エンド1行）', f'# shorts-{n}「{title}」 Flow 6カット(360p) → 1080x1920 / 27秒\n#   flow{n}_v1_subs.mp4 : 字幕あり（年号のみ＋エンド1行）')
    s = s.replace('E:/syowa/anokoro/shorts-17/generation', f'E:/syowa/anokoro/shorts-{n}/generation')
    s = s.replace('flow17_v1_subs.mp4', f'flow{n}_v1_subs.mp4').replace('flow17_v2_subs.mp4', f'flow{n}_v2_subs.mp4').replace('flow17_v1_nosubs.mp4', f'flow{n}_v1_nosubs.mp4')
    (gen/f'build_flow{n}.sh').write_text(s, encoding='utf-8')
    print('prepped', n, title)
