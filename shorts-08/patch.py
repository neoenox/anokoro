import pathlib
p=pathlib.Path('E:/syowa/anokoro/shorts-08/制作指示書.md')
t=p.read_text(encoding='utf-8')
t=t.replace('| タイトル（仮） | 買い物・お金 |','| タイトル（仮） | 買い物・お金（コンビニと支払いの変化） |')
t=t.replace('## 5. ステータス','## 5. Ask Studio 提案の反映（2026-12-07）\n- タイトル案: 「1985年と2005年で『買い物・お金』が別世界すぎた」\n- カバー画像: 3年代が同時に見える瞬間、または1985年のカットを指定\n- テーマは Ask Studio 推奨の「コンビニ・自動販売機（価格の変化）」と一致\n\n## 6. ステータス')
p.write_text(t,encoding='utf-8')
print('updated')
