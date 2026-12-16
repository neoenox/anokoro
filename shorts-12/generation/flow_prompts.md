# shorts-12「クリスマスの夜、家族の食卓」 Flow 用プロンプト

- 公開目標: 2026-12-23 21:00 JST
- 6秒 × 6カット = **36cr** / 9:16 / 音声OFF / カメラ固定
- **6本を一気に生成する（360p / 音声OFF）**。各プロンプトの末尾にも明記している
- 編集後: 2 + 5×4 + 5 = **27秒**
- 出力は**360×640**（モデル固定）。プロンプトには実際の出力解像度 **`360x640`** を書く
  （1080pはこちらの編集工程で作る。プロンプトに1080pと書いても效果なし・shorts-11で実証）

## Cut 1 — 1985 居間全景
```text
Vertical 9:16, 360p (360x640), 6 seconds, one continuous static shot. Japan, 1985, Christmas night.
A small Japanese living room with tatami floor and a low wooden table: a small artificial
Christmas tree in the corner with warm incandescent bulbs, a low table covered with a plain
white cloth. The tree bulbs glow softly and their light moves very slowly across the tatami.
Static tripod camera at seated eye height, no movement. Warm tungsten light, fine 35mm grain.
Photorealistic Japanese cinema realism. Silent room. Generate all six shots at 360p in one batch.
```

## Cut 2 — 1985 バタークリームケーキ
```text
Vertical 9:16, 360p (360x640), 6 seconds, one continuous static close-up. Japan, 1985, Christmas
night. On a low wooden table: a round buttercream cake with hard decorative icing and a few
thin candles in a plain white plate. No packaging, no box, no writing, no labels. The candle
flames flicker very slowly and the light moves on the icing. Static macro camera, shallow
depth of field, no movement. Warm dim light, fine 35mm grain. Photorealistic Japanese cinema
realism. Silent room. Generate all six shots at 360p in one batch.
```

## Cut 3 — 1995 ショートケーキ
```text
Vertical 9:16, 360p (360x640), 6 seconds, one continuous static close-up. Japan, 1995, Christmas
night. On a table with a white cloth: a round strawberry shortcake with whipped cream and
whole strawberries on a plain white plate, a few thin candles. The candle flames flicker very
slowly. Static macro camera, shallow depth of field, no movement. Cool white room light mixed
with warm candlelight, fine 35mm grain. Photorealistic Japanese cinema realism. Silent room. Generate all six shots at 360p in one batch.
```

## Cut 4 — 1995 ツリーと居間
```text
Vertical 9:16, 360p (360x640), 6 seconds, one continuous static shot. Japan, 1995, Christmas night.
A Japanese living room with a low table and a small artificial Christmas tree with warm fairy
lights, the room lit by a television off-frame. The fairy lights pulse very slowly and their
reflection moves on the tabletop. Static tripod camera, no movement. Warm light with cool
shadow, fine 35mm grain. Photorealistic Japanese cinema realism. Silent room. Generate all six shots at 360p in one batch.
```

## Cut 5 — 2005 卓上
```text
Vertical 9:16, 360p (360x640), 6 seconds, one continuous static shot. Japan, 2005, Christmas night.
A dining table with a whole cake on a plain white stand, a plate of fried chicken pieces, and
a bowl of green salad. No packaging, no buckets, no labels, no writing anywhere. Cool LED
garland light from off-frame moves very slowly across the table. Static camera, no movement.
Cool light with warm accents, fine 35mm grain. Photorealistic Japanese cinema realism.
Silent room. Generate all six shots at 360p in one batch.
```

## Cut 6 — 電飾の灯り（余韻）
```text
Vertical 9:16, 360p (360x640), 6 seconds, one continuous static shot. A dark Japanese room on a
winter night, lit only by a string of small warm lights just off-frame. The light slides very
slowly across the tatami floor and the edge of a low table. Static tripod camera, identical
framing to the opening shot. Deep shadow with warm points of light, heavy 35mm grain.
Photorealistic Japanese cinema realism. Silent room. Generate all six shots at 360p in one batch.
```

## 編集

- `build_flow12.sh`（shorts-11 と同型）で **360→1080×1920** に拡大 / 30fps / crf21
- 字幕: 1985「バタークリームと豆電球」0-7 / 1995「生クリームと電飾」7-17 /
  2005「LEDとホールケーキ」17-22 / エンド「あのころ。」23-27（y=1150）
- BGM: 魔王魂「ピアノ20（移りゆく景色）」

## 失敗時の考え方

- ケーキの箱・店・カードが出たら、**卓上だけの構図**にして再生成
- チキンが容器ごと出たら「pieces only」で構図を寄せる
- 部屋がバラバラになったら Cut 1 の文言を一字一句コピーして揃える（Ingredientsは効かない）
