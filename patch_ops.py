import pathlib
p=pathlib.Path('E:/syowa/anokoro/OPERATIONS.md')
t=p.read_text(encoding='utf-8')
add=[
'### 商業施設・看板のロゴ対策（shorts-08で確立・2026-12-07）',
'',
'「商店街・コンビニ・買い物」系のテーマでは、プロンプトに「No readable text / No brand logos」と書いても H3 は看板・商品棚・レシート・カードに実在ロゴ（7-Eleven、Coca-Cola、NEC、UnionPay）や判読可能な文字を描きがち。shorts-08 では初回8カット中6カット、再生成後も5カットでロゴが検出された。',
'',
'**唯一確実な対策は「商業物を構図から排除する」こと**：',
'- 店先・看板・商品棚・レジ・カードを一切映さず、壁・路面・空だけを映す',
'- 具体的には「The camera faces only a plain blank wall, a paved sidewalk, and a single street lamp. No storefronts, no shop signs, no logos, no text, no readable characters anywhere.」',
'- 手元を映す場合も「手のひらと硬貨だけ」に絞り、文字が乗る媒体（カード、レシート、商品パッケージ）を画面外に出す',
'- 「plain unbranded」の強調だけでは不安定（shorts-05の教訓と同じ）',
'',
'→ テーマ選定時に「ロゴが必然的に登場する商業施設」を避けるか、構図を最初から「壁・空・小道具のみ」に設計する。',
''
]
marker='### H3のロゴ・機器描画の教訓'
if '商業施設・看板のロゴ対策' not in t and marker in t:
    t=t.replace(marker, chr(10).join(add)+chr(10)+marker)
    p.write_text(t,encoding='utf-8')
    print('added')
else:
    print('exists or marker missing')
