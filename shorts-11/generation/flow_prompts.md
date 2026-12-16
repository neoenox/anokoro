# Shorts第11作「台所の朝ごはん」 Flow 用プロンプト

- 公開目標: **2026-12-19 21:00 JST**
- 6秒 × 6カット = **36cr**（リテイク込みで48crまで）
- **9:16 / 1080×1920（各プロンプトに明記）** / 音声OFF / カメラ固定
- 編集後: 2 + 5×4 + 5 = **27秒**

## 解像度の扱い

- プロンプトにはすべて **`Vertical 9:16, 1080x1920`** と書く
- ただし実際の出力解像度は**モデルとクレジットで決まる**。Omni 1.2 Flash は 360×640
  （shorts-09/10 の実測）。1080p対応のモデルを使うときはそのまま 1080×1920 で出力される
- 360pしか出せない場合の編集: `scale=1080:1920:flags=lanczos` ＋ 軽シャープ ＋ グレイン(alls=3)
  で 1080×1920 に拡大（`OPERATIONS.md §10`）
- 中間解像度（720×1280）で出力できる場合はそれを優先する。拡大倍率が下がるほど甘さが減る

## カット割

| # | 年代 | 内容 | 使用 |
| --- | --- | --- | --- |
| 1 | 1985 | 台所全景（ガスコンロ・炊飯器・2ドア冷蔵庫）フック | 2秒 |
| 2 | 1985 | 食卓の朝ごはん（焼き魚・味噌汁の椀・ご飯茶碗） | 5秒 |
| 3 | 1995 | 電子レンジの扉を開ける手元 | 5秒 |
| 4 | 1995 | トースターから食パンを取り出す手元 | 5秒 |
| 5 | 2005 | ステンレス大型冷蔵庫の扉が閉まる | 5秒 |
| 6 | 共通 | 朝の台所の窓辺（余韻・ループ） | 5秒 |

## プロンプト（そのまま貼る）

### Cut 1 — 1985 台所全景
```text
Vertical 9:16, 360x640, 6 seconds, one continuous static shot. Japan, 1985, early morning. A small
Japanese kitchen with a wooden counter, a two-burner gas stove, a white rice cooker, and a
small two-door refrigerator with a completely blank front. Morning sunlight comes through a
window on the left and moves very slowly across the counter. Static tripod camera, no
movement. Warm morning light, fine 35mm grain. Photorealistic Japanese cinema realism.
Silent room.
```

### Cut 2 — 1985 食卓の朝ごはん
```text
Vertical 9:16, 360x640, 6 seconds, one continuous static close-up. Japan, 1985, early morning. A low
wooden table with a Japanese breakfast: a grilled fish on a plain plate, a bowl of miso soup,
a rice bowl, and a small teacup. No packaging, no packets, no labels. Soft morning light
moves very slowly across the tabletop. Static camera, shallow depth of field, no movement.
Warm light, fine 35mm grain. Photorealistic Japanese cinema realism. Silent room.
```

### Cut 3 — 1995 電子レンジ
```text
Vertical 9:16, 360x640, 6 seconds, one continuous static close-up. Japan, 1995, early morning. A white
microwave oven on a kitchen counter with a completely blank front panel and no lit display. A
hand opens the door and the interior light comes on, showing a plain white plate. Static
camera, shallow depth of field, no movement. Cool morning light mixed with warm room light,
fine 35mm grain. Photorealistic Japanese cinema realism. Silent room.
```

### Cut 4 — 1995 トースター
```text
Vertical 9:16, 360x640, 6 seconds, one continuous static close-up. Japan, 1995, early morning. A small
silver pop-up toaster on a kitchen counter with a blank unmarked body. A hand pulls out a
slice of toast and the toast steams very slightly. Static camera, shallow depth of field, no
movement. Warm morning light, fine 35mm grain. Photorealistic Japanese cinema realism.
Silent room.
```

### Cut 5 — 2005 大型冷蔵庫
```text
Vertical 9:16, 360x640, 6 seconds, one continuous static shot. Japan, 2005, early morning. A tall
stainless-steel refrigerator in a modern Japanese kitchen, its front completely blank with no
logos and no displays. A hand pushes the door closed and it settles shut. Static camera, no
movement. Neutral morning light, fine 35mm grain. Photorealistic Japanese cinema realism.
Silent room.
```

### Cut 6 — 朝の台所の窓辺（余韻）
```text
Vertical 9:16, 360x640, 6 seconds, one continuous static shot. A Japanese kitchen window at dawn, with
a plain counter and a single cup in silhouette. Morning light grows very slowly and the
curtain edge lifts slightly in a draft. Static tripod camera, identical framing to the
opening shot. Deep shadow with warm light, heavy 35mm grain. Photorealistic Japanese cinema
realism. Silent room.
```

## 注意

- 湯気は煙として描かれるため、書くなら「very slightly」。鍋・やかんは映さない
- 冷蔵庫・レンジ・トースターは「blank front panel / no lit display」
- 牛乳パック・食品パッケージ・調味料ボトルは映さない（文字とブランドの温床）
- 手元カット（3・4・5）は指の破綻が出たら「手の甲だけ」「扉だけ」に単純化して1回だけリテイク
