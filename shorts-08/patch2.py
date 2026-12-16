import pathlib
p=pathlib.Path('E:/syowa/anokoro/shorts-08/制作指示書.md')
t=p.read_text(encoding='utf-8')
if 'Ask Studio 詳細戦略反映' not in t:
    t += '\n## 7. Ask Studio 詳細戦略反映（2026-12-07）\n- テーマは「駄菓子屋とコンビニの買い食い文化」を主軸に調整\n- タイトル案: 「10円玉からコンビニへ。1985・1995・2005年の買い食い｜あのころ。」\n- サムネイル: 人物の顔は出さず、駄菓子屋の紙包みとコンビニのレジ袋を上下2分割で対比\n'
    p.write_text(t,encoding='utf-8')
    print('updated')
else:
    print('already')
