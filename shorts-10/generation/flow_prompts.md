# shorts-10「大晦日の茶の間とテレビ」 Flow 用プロンプト

- 予算: **50cr**（6秒 = 6cr）
- 構成: **6カット × 6秒 = 36cr ＋ リテイク2回（12cr）＝ 48cr**、残2cr
- 出力: 360p / 6.04秒 / 24fps / 音声付き（編集で破棄）
- 編集後: 2 + 5×4 + 5 = **27秒**（9:16 / 1080×1920）
- 元資料: `../制作指示書.md` §5 / `../../OPERATIONS.md` §10

> **Ingredients（参照画像）は使わない。** shorts-09 の実測で部屋は固定されず、
> 画像生成にもクレジットを使う可能性がある。残りをリテイクに回す。
> 代わりに「TVの位置・こたつの位置・カメラ高さ」を全カットの文言で揃える。

## 0. Flow 設定

| 項目 | 値 |
| --- | --- |
| モデル | Omni 1.2 Flash（360p） |
| アスペクト | 9:16 |
| 尺 | 6秒 |
| 音声 | **OFF** |
| カメラ | 全カット固定 |

## 1. 生成順（クレジットを守る）

1. **Cut 1**（6cr）… 部屋の基準になる。これがダメなら全部やり直しなので最初
2. Cut 2（6cr）… TV画面の処理を確認
3. Cut 4（6cr）… 2005の機器
4. Cut 3（6cr）… 手元（崩れやすい）
5. Cut 5（6cr）… 手元（崩れやすい）
6. Cut 6（6cr）… 余韻・ループ
7. 失敗カットをリテイク（最大2回 / 12cr）

## 2. カット別プロンプト（6秒・そのまま貼る）

### Cut 1 — 1985 茶の間全景
```text
Vertical 9:16, 6 seconds, one continuous static shot. Japan, 1985, New Year's Eve night.
A small Japanese living room with tatami floor and shoji screens: a wood-cabinet CRT
television on the floor in the far corner, a low wooden kotatsu table in the centre, a
kerosene space heater beside it. The television screen glows softly and its light moves
very slowly across the tatami. Static tripod camera at seated eye height, no movement.
Warm tungsten light, deep shadow, fine 35mm grain. Photorealistic Japanese cinema realism.
Silent room.
```

### Cut 2 — 1985 ブラウン管TV正面
```text
Vertical 9:16, 6 seconds, one continuous static shot. Japan, 1985. A straight-on view of a
wood-cabinet CRT television in a dark tatami room at night: the curved glass screen is
filled only with soft blurred colour light, there is no picture and no writing anywhere,
and the cabinet has plain physical dials. The glow pulses very slowly and the room light
shifts with it. Static tripod camera, no movement. Warm tungsten light, deep shadow, fine
35mm grain. Photorealistic Japanese cinema realism. Silent room.
```

### Cut 3 — 1995 リモコンの手元
```text
Vertical 9:16, 6 seconds, one continuous static close-up. Japan, 1995. A hand rests on a
plain black television remote control lying on a wooden kotatsu table; its buttons are
completely blank and unmarked. One finger presses a button once, and the blurred glow of a
CRT television in the background changes brightness. Static macro camera, shallow depth of
field, no movement. Warm low light, fine 35mm grain. Photorealistic Japanese cinema
realism. Silent room.
```

### Cut 4 — 2005 薄型TVとレコーダー
```text
Vertical 9:16, 6 seconds, one continuous static shot. Japan, 2005. A Japanese living room
with tatami floor and shoji screens at night: a thin black flat-panel television on a low
wooden stand, with a slim silver DVD recorder beneath it. Both bezels are completely blank
and no displays are lit. The television picture glows and shifts very slowly, reflecting
faintly on the tatami. Static tripod camera at seated eye height, no movement. Mixed warm
and cool light, fine 35mm grain. Photorealistic Japanese cinema realism. Silent room.
```

### Cut 5 — 2005 折りたたみ携帯
```text
Vertical 9:16, 6 seconds, one continuous static close-up. Japan, 2005. A hand holds a
closed silver flip phone with a completely blank, unmarked body, above a kotatsu at night
with television light behind it. The hand closes the phone and lowers it out of frame.
Static camera, shallow depth of field, no movement. Low warm light, fine 35mm grain.
Photorealistic Japanese cinema realism. Silent room.
```

### Cut 6 — 夜の茶の間（余韻・ループ）
```text
Vertical 9:16, 6 seconds, one continuous static shot. A Japanese tatami room at night with
shoji screens closed and a low wooden kotatsu table in the centre, lit only by the glow of
a television off-frame. The light pulses gently and slides very slowly across the shoji and
the kotatsu. Static tripod camera, identical framing to the opening shot. Deep blue shadow
with warm light, heavy 35mm grain. Photorealistic Japanese cinema realism. Silent room.
```

## 3. 各カットの禁止事項（文章で書かず、上の肯定文で担保する）

| 出したくないもの | 担保している書き方 |
| --- | --- |
| TV画面の番組・文字・ロゴ | 「soft blurred colour light」「no picture and no writing」 |
| リモコンのボタン文字 | 「completely blank and unmarked」 |
| レコーダーの表示・数字 | 「no displays are lit」 |
| スマホ（2007年〜） | 2005は「flip phone」のみ |
| 湯気・煙 | 湯気の記述を一切入れない（やかんを出さない） |
| 顔 | 手元のカットのみ。顔を出さない |

## 4. 編集

| カット | 生成 | 使用 | 備考 |
| --- | --- | --- | --- |
| 1 | 6秒 | 2秒 | フック。1.0〜3.0秒 |
| 2〜5 | 6秒 | 各5秒 | 0.5〜5.5秒 |
| 6 | 6秒 | 5秒 | 終端フレーム保持 |
| 合計 | — | 27秒 | 1080×1920 / 30fps（24→30変換） |

字幕（`shorts-09/generation/make_flow_overlays.py` を流用）:
- 1985年「こたつとブラウン管」（0〜7秒）
- 1995年「リモコンとビデオ」（7〜12秒）
- 2005年「薄型と折りたたみ携帯」（12〜22秒）
- エンド「あのころ。」（23〜27秒、y=1150）

## 5. 失敗時の考え方

- 手元（Cut 3・5）が崩れたら、**指先を画面外に出す**か「手の甲だけ」に変えて再生成
- TV画面に文字が湧いたら、**TVを斜めから／画面を暗く**して再生成（文言で消そうとしない）
- 部屋が他カットと違いすぎたら、Cut 1 の文言（TVの位置・こたつ・カメラ高さ）を一字一句コピーして揃える
- リテイクは2回まで。残り2crは温存

## 6. リテイク（2026-12-10 v1 の QC 結果）

初回6カットのうち **Cut 3（1995 リモコン）だけ不合格**。リモコンに印字が出て、背景のTVに人物が映った。
背景のTVを画面外に追い出し、リモコンの文字を消す。**1回 = 6cr**。

```text
Vertical 9:16, 6 seconds, one continuous static close-up. Japan, 1995. A hand rests on a
plain black television remote control on a wooden kotatsu table; the remote has only a few
large unmarked rubber buttons and no printed lettering at all. One finger presses a button
once. The background is a dim tatami room sinking into shadow, lit only by soft blurred
colour light from a television that is off-frame; no screen and no figures are visible.
Static macro camera, shallow depth of field, no movement. Warm low light, fine 35mm grain.
Photorealistic Japanese cinema realism. Silent room.
```

差し替え手順: 新しいファイルを `segments/c3.mp4` に上書き → `bash build_flow10.sh subs` で再ビルド
（出力名は `flow10_v2_subs.mp4` に変える。v1 は保存）。

他カットの許容判断:
- Cut 1: 壁カレンダーに数字（小さく年代相応）、ストーブの炎が明るい → 許容
- Cut 4: ベゼル・レコーダー前面に小さい文字 → 許容
- Cut 5: 背景TVがやや明るいが人物は判別しにくい → 許容
