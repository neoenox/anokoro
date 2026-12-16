import json, re, statistics
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
root = Path('E:/syowa/anokoro')
raw = json.load(open(root/'research/yt_search_raw.json', encoding='utf-8'))
from collections import defaultdict
g = defaultdict(list)
for v in raw['videos']:
    if v.get('durationSec') and v.get('viewCount') is not None and re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', v['channelTitle']):
        g[v['channelTitle']].append(v['durationSec'])
print('channel median durations (sample>=3):')
for name, ds in sorted(g.items(), key=lambda kv: -len(kv[1])):
    if len(ds) >= 3:
        print(name, 'n=', len(ds), 'medianDur=', int(statistics.median(ds)))
texts = {
 18: '揚げパンと瓶牛乳の給食',
 19: '鉛筆と時計の受験の朝',
 20: '卓球台とベーゴマの夕方',
 21: '雪の日の朝の玄関',
 22: '布団に入る前の静かな夜',
}
W,H = 1080,1920
for n, text in texts.items():
    out = root/f'shorts-{n}/generation/overlays_hook'
    out.mkdir(parents=True, exist_ok=True)
    im = Image.new('RGBA',(W,H),(0,0,0,0)); d = ImageDraw.Draw(im)
    size = 96
    f = ImageFont.truetype('C:/Windows/Fonts/YuGothB.ttc', size)
    while size > 48:
        bb = d.textbbox((0,0), text, font=f, stroke_width=8)
        if bb[2]-bb[0] <= 980: break
        size -= 6; f = ImageFont.truetype('C:/Windows/Fonts/YuGothB.ttc', size)
    bb = d.textbbox((0,0), text, font=f, stroke_width=8)
    x = (W-(bb[2]-bb[0]))/2-bb[0]; y = 110-bb[1]
    d.text((x,y), text, font=f, fill=(255,255,255,255), stroke_width=8, stroke_fill=(0,0,0,200))
    im.save(out/'hook_title.png')
    print('hook', n, text, 'size=', size)
