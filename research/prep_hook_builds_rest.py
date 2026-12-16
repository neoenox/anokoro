from pathlib import Path
root = Path('E:/syowa/anokoro')
tmpl = (root/'shorts-17/generation/build_flow17_hook.sh').read_text(encoding='utf-8')
titles = {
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
for n, title in titles.items():
    s = tmpl.replace('「銭湯とお風呂上がりの牛乳」', f'「{title}」')
    s = s.replace('shorts-17', f'shorts-{n}')
    s = s.replace('flow17_hook', f'flow{n}_hook')
    out = root/f'shorts-{n}/generation/build_flow{n}_hook.sh'
    out.write_text(s, encoding='utf-8')
    print('hookbuild', n, 'exists=', out.exists())
