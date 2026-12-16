import pathlib
p=pathlib.Path('E:/syowa/anokoro/shorts-08/generation/make_overlays.py')
t=p.read_text(encoding='utf-8')
t=t.replace("('era1995', '1995年', 'コンビニとテレカ'),","('era1995', '1995年', '硬貨とコンビニ'),")
t=t.replace("('era2005', '2005年', 'ICカードとお財布'),","('era2005', '2005年', '買い物かごと夕暮れ'),")
p.write_text(t,encoding='utf-8')
print('keywords updated')
