# shorts-09「教室・給食」 Google Flow プロンプト（正本）

- 予算: 50クレジット / Omni 1.2 Flash 360p（6秒 = 6cr）
- 構成: **6カット × 6秒 = 36cr ＋ リテイク2回（12cr）＝ 48cr**
- 編集後: 27秒（Shorts / 9:16）
- 元資料: `../制作指示書.md`（カット割・年代考証） / `../../OPERATIONS.md`
- 音声: 全カット無音（BGMのみ運用）。Flow の音声トグルは **OFF**

> この用語・数値は 2026-12 時点の画面で確認したもの。モデル名・解像度・クレジットは変わるので生成前に再確認する。

```mermaid
flowchart LR
  P[Plate A-D 画像生成<br/>4枚] --> I[Ingredients 登録]
  I --> C1[Cut1 6cr<br/>撤退判断]
  C1 --> C2[Cut2-5 24cr]
  C2 --> C3[Cut6 6cr]
  C3 --> R[リテイク 最大12cr]
```

---

## 1. クレジット計算

| プラン | 生成 | リテイク | 合計 | 尺 | 判定 |
| --- | --- | --- | --- | --- | --- |
| 8カット × 8秒 | 64cr | 0 | 64cr | 38秒 | 不可（超過） |
| 8カット × 6秒 | 48cr | 0 | 48cr | 37秒 | 危険（失敗1本で詰む） |
| 7カット × 6秒 | 42cr | 1回 | 48cr | 32秒 | 可 |
| **6カット × 6秒** | **36cr** | **2回** | **48cr** | **27秒** | **採用** |
| 5カット × 6秒 | 30cr | 3回 | 48cr | 25秒 | 余裕あり |

採用理由: 360pでは黒板の文字湧き・食器の年代違いが高確率で出る。**リテイク0のプランが最も高くつく**。
最も崩れる人物カット（後ろ姿）を落とし、給食を軸に3年代を並べる構成にする。

---

## 2. カット表

| # | 年代 | 内容 | 生成 | 使用 | cr |
| --- | --- | --- | --- | --- | --- |
| 1 | 1985 | 教室全景・夕光（フック） | 6秒 | 2秒 | 6 |
| 2 | 1985 | 給食（アルマイト・瓶牛乳・先割れスプーン） | 6秒 | 5秒 | 6 |
| 3 | 1995 | 給食（プラ容器・紙パック）＋奥に黒板とクリーナー | 6秒 | 5秒 | 6 |
| 4 | 2005 | 給食（トレイ・プラ） | 6秒 | 5秒 | 6 |
| 5 | 2005 | 机とホワイトボード | 6秒 | 5秒 | 6 |
| 6 | 共通 | 夕暮れの教室（余韻・ループ） | 6秒 | 5秒 | 6 |
| | | | | **27秒** | **36** |

黒板消しクリーナーは独立カットにせず Cut 3 の背景に置く（1本分の節約）。
6秒から5秒使うと前後トリムが0.5秒しかないため、動作は「very slowly」で指定する。

---

## 3. Flow 設定

| 項目 | 値 | 理由 |
| --- | --- | --- |
| モデル | Omni 1.2 Flash（360p） | 予算内。検証用途 |
| アスペクト | 9:16 | Shorts 用 |
| 尺 | 6秒 | 6cr/本 |
| 音声 | OFF | セリフ混入防止 |
| カメラ | 全カット固定 | 時間方向破綻の回避 |

---

## 4. Ingredients（参照画像）— 3年代の教室を固定

画像生成に以下を貼り、Plate A/B/C/D を作る。**4枚とも構図を同一**に（窓=左、黒板=奥、机=手前）。
Flow の **Ingredients to Video** に登録してから各カットを生成する。

> **実測（2026-12-09）: Ingredients を付けても部屋の同一性は保たれなかった。**
> Cut1 / Cut5 / Cut6 が別々の教室として生成された（机の形状・壁・床・画角が不一致）。
> 「同じ教室」を担保できるのは、現状では**同じクリップ内の連続性だけ**。
> カット間の一致は編集（寄り/引きの統一、色調補正）で寄せる前提で考える。

### Plate A — 1985
```text
Photorealistic still, vertical 9:16. A Japanese elementary school classroom in 1985.
Camera at the back of the room looking toward a green chalkboard on the far wall,
large windows on the left side, wooden two-person desks with slatted wooden tops
and wooden chairs in rows. Late afternoon summer sunlight rakes across the desks.
Empty room, no people, no writing on the chalkboard, no posters with letters.
Warm muted film grade, fine grain, 35mm look.
```

### Plate B — 1995
```text
Photorealistic still, vertical 9:16. The same Japanese elementary school classroom
in 1995, identical camera position and room layout: green chalkboard on the far wall,
large windows on the left, rows of wooden-topped desks with light steel legs and
grey PVC chairs, a wall-mounted chalk-eraser cleaner box beside the chalkboard.
Empty room, no people, no writing on the board. Late afternoon summer light.
Warm muted film grade, fine grain, 35mm look.
```

### Plate C — 2005
```text
Photorealistic still, vertical 9:16. The same Japanese elementary school classroom
in 2005, identical camera position and room layout: a blank whiteboard on the far
wall with a marker tray, large windows on the left, rows of single-seat desks with
light wood tops and grey steel legs. Empty room, no people, no writing anywhere,
no projector, no computer, no screen. Late afternoon summer light. Natural slightly
cooler grade, fine grain, 35mm look.
```

### Plate D — 夕暮れ（共通・年代非依存）
```text
Photorealistic still, vertical 9:16. A Japanese elementary school classroom at dusk,
camera at the back of the room looking toward the far wall, large windows on the left.
Desks in silhouette, deep blue evening light with the last warm glow on the far wall.
Empty room, no people, no text. Film grade, fine grain.
```

---

## 5. カット別プロンプト（6秒・そのまま貼る）

### Cut 1（Plate A 添付）
```text
Vertical 9:16, 6 seconds, one continuous static shot. Japan, 1985. An empty Japanese
elementary school classroom: a green chalkboard on the far wall, large windows on the
left, rows of wooden two-person desks with slatted wooden tops. Late summer afternoon
sunlight moves very slowly across the desktops while fine dust drifts in the light.
Static tripod camera, no movement. Warm low sun, soft haze, muted warm palette, fine
35mm film grain. Photorealistic Japanese cinema realism. Silent room.
```

### Cut 2（Plate A 添付）
```text
Vertical 9:16, 6 seconds, one continuous static close-up. Japan, 1985. On a wooden
school desk: an aluminium lunch tray with an aluminium cup and a shallow aluminium
dish, a split-tip metal spoon, and a glass bottle of milk with a paper cap. Steam rises
very slowly from the dish. Static macro camera, shallow depth of field, no movement.
Warm side light, soft highlights on the metal, muted warm palette, fine 35mm grain.
Photorealistic Japanese cinema realism. Silent room.
```

### Cut 3（Plate B 添付 / 主役は給食、黒板は背景）
```text
Vertical 9:16, 6 seconds, one continuous static close-up. Japan, 1995. On a
wooden-topped school desk: a plastic lunch tray with a plastic compartment dish, a
plastic spoon, and a small paper carton of milk. Behind it, softly out of focus, a
completely blank green chalkboard with a wall-mounted chalk-eraser cleaner box beside
it. Steam rises very slowly from the dish. Static macro camera, shallow depth of field,
no movement. Bright daylight, fine 35mm grain. Photorealistic Japanese cinema realism.
Silent room.
```

### Cut 4（Plate C 添付）
```text
Vertical 9:16, 6 seconds, one continuous static close-up. Japan, 2005. On a light-wood
school desk: a plastic lunch tray with two plastic containers, a plastic spoon and fork,
a paper carton of milk, and a small folded paper napkin. Steam rises very slowly from
the hot container. Static macro camera, shallow depth of field, no movement. Bright
neutral daylight, clean highlights, fine grain. Photorealistic Japanese cinema realism.
Silent room.
```

### Cut 5（Plate C 添付）
```text
Vertical 9:16, 6 seconds, one continuous static shot. Japan, 2005. A completely blank
whiteboard on the far wall of a Japanese elementary school classroom, with a marker tray,
and the first row of single-seat desks with light wood tops and grey steel legs.
Afternoon light moves very slowly across the whiteboard surface. Static tripod camera
straight-on, no movement. Clean neutral daylight, crisp film-like grade, fine grain.
Photorealistic Japanese cinema realism. Silent room.
```

### Cut 6（Plate D 添付 / 終了フレームに Cut1 冒頭フレーム）
```text
Vertical 9:16, 6 seconds, one continuous static shot. A Japanese elementary school
classroom at dusk, camera at the back of the room looking toward the far wall with large
windows on the left. Empty desks in silhouette, the last warm glow on the far wall fades
very slowly into deep blue evening light. Static tripod camera, identical framing to the
opening shot. Heavy 35mm grain, soft halation. Photorealistic Japanese cinema realism.
Silent room.
```

---

## 6. Frames to Video（ループ接続）

1. Cut 1 を生成 → **冒頭フレームをPNGで書き出す**（`flow_cut1_first.png`）
2. Cut 6 を **Frames to Video** で再生成し、**終了フレームにそのPNG** を指定
3. Cut 6 末尾 = Cut 1 冒頭 になり、編集で直結できる

Cut 1 を先に作るのが順序。Cut 6 は2回生成になるので、クレジットは 6+6 を見込む
（厳しい場合はループ接続を諦め、通常生成の Cut 6 を使う）。

---

## 7. 編集

| カット | 生成 | 使用 | 備考 |
| --- | --- | --- | --- |
| 1 | 6秒 | 2秒 | 冒頭0.5秒は動き出しが不安定なので 1.0〜3.0秒 |
| 2〜5 | 6秒 | 各5秒 | 0.5〜5.5秒 |
| 6 | 6秒 | 5秒 | 終端をフレーム保持 |
| 合計 | — | 27秒 | 1080×1920 / 30fps / crf18 |

ファイル名は ASCII で `segments/flow_cut1.mp4` 〜 `flow_cut6.mp4`。

---

## 8. 360p の扱い

- 360×640 → 1080×1920 は **3倍アップスケール**。ディテールは戻らない
- 今回の目的は「構図・年代一致・モーション破綻」の判定。**出荷用ではない**
- 妥協するなら `scale=1080:1920:flags=lanczos, unsharp=3:3:0.4` に軽いグレインを足して
  フィルムっぽい柔らかさに寄せる
- 合格したカットだけ、後日クレジットを足して高解像度で再生成するのが正道
- 50crで完成品を出す判断はしない

---

## 9. 進め方（クレジットを守る順序）

1. Plate A〜D を画像生成（クレジット消費は画像側の規定に従う）
2. **Cut 1 だけ生成（6cr）** → 360pの見え方・構図・Ingredients の効きを確認
3. 合格なら Cut 2〜5（24cr）
4. 結果を見て Cut 6（6cr）＋リテイク（最大12cr）
5. 「360pは使えない」と判断したら中止して残クレジットを温存

最初の6crで撤退判断できるのがこの順序の利点。一括投入はしない。

---

## 10. チェックリスト

- [ ] 4枚の Plate が同じ部屋に見える
- [ ] 黒板／ホワイトボードが無地
- [ ] 食器が年代どおり（アルマイト / プラ / トレイ）
- [ ] 6秒間カメラが動いていない
- [ ] 音声が混ざっていない
- [ ] Cut 6 末尾が Cut 1 冒頭と一致

最終確認は `OPERATIONS.md §6` の Google AI レビュー（時間方向QC）に回す。

---

## 11. 生成結果QC（2026-12-09 受領 / 6本）

コンタクトシート: `qc/sheet.jpg`、ループ比較: `qc/loop.jpg`（左=Cut1冒頭 / 右=Cut6最終）

### 11-1. ファイル対応

受領時の「上からcut1」はファイル名と一致しなかったため、**内容から対応付けた**。

| カット | ファイル | 内容 | 判定 |
| --- | --- | --- | --- |
| Cut 1 | Sunlight_entering_empty_classroom | 1985 教室全景 | 可（壁に縦書き掲示・時計） |
| Cut 2 | School_lunch_tray_on_desk | 瓶牛乳＋白い器 | 条件付可（食器が年代違い・湯気が煙） |
| Cut 3 | Steam_rising_..._3ce143ef | ベージュトレイ＋プラ容器＋牛乳パック | 不可（読める文字・ブランド風） |
| Cut 4 | Steam_rising_..._c4978433 | 白トレイ＋透明容器＋牛乳パック | 不可（同上） |
| Cut 5 | Light_moves_across_blank_whiteboard | 2005 白板 | 可（ただし別の教室） |
| Cut 6 | Empty_classroom_fading_to_dusk | 夕暮れ | 可（画角がCut1と不一致） |

### 11-2. 技術値（全6本共通）

- 360×640 / 6.04秒 / **24fps** / h264 + AAC 128kbps
- 音声はデジタル無音ではない: max **-15.5 dB**（Cut2・Cut5）、mean -42〜-54dB
  → 編集で音声トラックを破棄する（BGMのみ運用）。環境音を拾っている前提で扱う
- 既存パイプラインは30fps。`fps=30` 変換が必要

### 11-3. NG詳細

1. **ブランド風牛乳パック**（Cut3/4/5）… 「牛乳」等が読める。明治風の配色。文字なし指示は効かない（H3と同じ）
2. **1985の食器がアルマイトでない** … 白いプラ/陶器風。年代の背骨（アルマイト→プラ→トレイ）が成立していない
3. **湯気が煙になる** … Cut2の湯気が煙の塊。Veo/Omniは湯気を煙として描く。給食カットでは湯気を入れない方が安全
4. **部屋の同一性なし** … Cut1（木製2人掛け・木床）/ Cut5（1人掛け・白壁）/ Cut6（1人掛け・別配置）で別の教室
5. **壁面の文字** … Cut1に縦書き掲示物・時計・右側の貼り紙
6. **ループ不成立** … Cut6最終フレームはCut1冒頭よりワイドで机配置も違う。直結すると不連続

### 11-4. 学び（H3との比較）

- 画質・光・質感は明確に上。Cut1は実写級で、360pでも「絵」としての説得力がある
- 連続性はH3以下。Ingredients は部屋を固定しない
- 24fps出力なので既存の30fps編集に変換が要る
- 360p→1080pは3倍アップスケール。甘さは隠せない

### 11-5. 残クレジット（2cr）の使い道

- **使わない。**「1カット単発の画質は勝ち／連続性は負け」という判断材料は揃った
- 次回チャージ後にやるなら **1080pで Cut1＋Cut2 の2本だけ** → 画質の本採用判断
- そのときのプロンプト修正: 湯気の記述を削除、食器を「aluminium」で具体的に列挙、背景は無地の壁のみにする

---

## 12. テスト編集（2026-12-09）

ビルド: `bash build_flow_test.sh [all|reviewed]`（all=v2/v1_clean、reviewed=v4_reviewed）

| 出力 | 内容 | サイズ |
| --- | --- | --- |
| `flow_test_v2.mp4` | 字幕なし・出荷想定画質 | 7.9MB |
| `flow_test_v3_subs.mp4` | **字幕あり**・出荷想定画質 | 8.0MB |
| `flow_test_v1_clean.mp4` | 字幕なし・補正なし比較用 | 8.0MB |
| `flow_test_v4_reviewed.mp4` | レビュー反映版（字幕位置・キーワード・フェード修正） | 7.9MB |

Google AI レビューと採否は [../REVIEW_2026-12-09.md](../REVIEW_2026-12-09.md)。

### 字幕（元 `make_flow_overlays.py` / PNGは `overlays/`）

shorts-03 と同スタイル（白文字＋黒縁取り / YuGothB / YuGothM / 1080×1920 RGBA）。

| 表示 | 時刻 | テキスト |
| --- | --- | --- |
| 年代 | 0〜7秒 | 1985年 / 木の机とアルマイト |
| 年代 | 7〜12秒 | 1995年 / プラ容器と紙パック |
| 年代 | 12〜22秒 | 2005年 / 白いボードとトレイ |
| エンド | 23〜27秒 | あのころ。 / もう一度、あの日の景色へ。 |

- フェード: イン0.4秒 / アウト0.6秒（エンドは0.6秒イン）
- 位置: 年=y230（当初y400だと牛乳瓶・トレイに重なったため上へ）
- 20秒未満の食器寄りカットでも読めることは確認済み（`qc/subs_sheet.jpg`）

- 27.00秒 / 1080×1920 / 30fps / h264 crf21 / AAC 192k
- トリム: Cut1 = 1.0〜3.0秒、Cut2〜6 = 各0.5〜5.5秒
- 音声: BGM v7 のみ、**-13.7 LUFS**（チャンネル基準 -14.1 にほぼ一致）
- 24fps→30fps はフレーム複製（補間なし）。静止主体なので不自然さは出ない

### 目視（1:1クロップで確認: `qc/up_crop.jpg` / `qc/up_crop_grain.jpg`）

- 黒板のチョーク跡は滲む。木目のディテールは失われる
- 机の名札は判読不能な白いブロブ → 文字事故は逆に減る
- スマホ全画面の等倍観賞なら**許容範囲**。PCで拡大すると甘さが目立つ
- グレインは `alls=5/crf18` だと **112MB** になったため `alls=3/crf21` に変更（7.9MB）。グレインで甘さは多少隠せる

### 判断ポイント

- 画質は「ギリギリ許容」。単発カットの説得力は高い
- **Cut1→Cut5 で部屋が切り替わるのは編集では隠せない**。これが本採用の分かれ目
- 本番で使うなら 1080p 生成が必要（360pは拡大前提になる）
