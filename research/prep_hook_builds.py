from pathlib import Path
root = Path('E:/syowa/anokoro')
tmpl = (root/'shorts-17/generation/build_flow17_hook.sh').read_text(encoding='utf-8')
titles = {
 18:'給食の時間。牛乳とパンの30年',
 26:'成人式の朝。1985・1995・2005年の振袖',
 19:'受験の朝。1985・1995・2005年の試験会場',
 20:'児童館の夕方。1985・1995・2005年の放課後',
 21:'雪の日の朝。1985・1995・2005年の玄関',
}
for n, title in titles.items():
    s = tmpl.replace('「銭湯とお風呂上がりの牛乳」', f'「{title}」')
    s = s.replace('shorts-17', f'shorts-{n}')
    s = s.replace('flow17_hook', f'flow{n}_hook')
    out = root/f'shorts-{n}/generation/build_flow{n}_hook.sh'
    out.write_text(s, encoding='utf-8')
    print('hookbuild', n, 'exists=', out.exists(), 'chars=', len(s))
