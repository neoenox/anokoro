# shorts-13「冬の通学路」 Flow 用プロンプト

- 公開目標: 2026-12-25 21:00 JST
- 6秒 × 6カット = **36cr** / **9:16** / **生成 360×640 → 出力 1080×1920** / 音声OFF / カメラ固定
- **6本を一気に生成する（360p / 音声OFF）**
- 冒頭2秒に歩き出す動き。顔は出さない（足元・手元・後ろ姿のみ）

## Cut 1 — 1985 霜柱を踏む足元
```text
Vertical 9:16, 360p (360x640), 6 seconds, one continuous static shot from ground level.
Japan, 1985, winter morning. A child's feet in dark leather shoes and thick wool socks step
onto a frosted gravel path and begin walking toward the camera; white frost covers the ground.
Bare trees and a concrete block wall are out of focus behind. Static low camera, no movement.
Cold blue morning light, fine 35mm grain. Photorealistic Japanese cinema realism. Silent.
Generate all six shots at 360p in one batch.
```

## Cut 2 — 1985 手袋とランドセル
```text
Vertical 9:16, 360p (360x640), 6 seconds, one continuous static close-up. Japan, 1985, winter
morning. A small hand in a knitted wool mitten grips the shoulder strap of a dark leather
school backpack; the strap tightens slightly as the child walks. Static camera, shallow depth
of field, no movement. Cold morning light, fine 35mm grain. Photorealistic Japanese cinema
realism. Silent. Generate all six shots at 360p in one batch.
```

## Cut 3 — 1995 横断歩道の足元
```text
Vertical 9:16, 360p (360x640), 6 seconds, one continuous static shot from ground level.
Japan, 1995, winter morning. A child's feet in white sneakers walk quickly across a wide white
painted crosswalk stripe and pass out of frame; the asphalt is damp and grey. Static low
camera, no movement. Cool morning light, fine 35mm grain. Photorealistic Japanese cinema
realism. Silent. Generate all six shots at 360p in one batch.
```

## Cut 4 — 1995 後ろ姿
```text
Vertical 9:16, 360p (360x640), 6 seconds, one continuous static shot. Japan, 1995, winter
morning. A child is seen only from behind, walking away along a paved residential street,
wearing a navy nylon jacket and a dark school backpack; the face is never visible. The steps
are steady and the backpack sways slightly. Static camera behind the child, no movement. Cool
morning light, fine 35mm grain. Photorealistic Japanese cinema realism. Silent. Generate all
six shots at 360p in one batch.
```

## Cut 5 — 2005 ガードレール沿い
```text
Vertical 9:16, 360p (360x640), 6 seconds, one continuous static shot from ground level.
Japan, 2005, winter morning. A child's feet in sneakers walk along a paved street beside a
plain metal guardrail; the hem of a padded down jacket swings with each step and the feet pass
out of frame. Static low camera, no movement. Cold neutral morning light, fine 35mm grain.
Photorealistic Japanese cinema realism. Silent. Generate all six shots at 360p in one batch.
```

## Cut 6 — 遠景の後ろ姿（余韻）
```text
Vertical 9:16, 360p (360x640), 6 seconds, one continuous static shot. A residential street on
a winter morning, timeless: a small distant figure with a school backpack walks away down the
road and slowly becomes smaller. Bare trees, low sun, frost on the road surface. Static camera,
no movement. Cold light, heavy 35mm grain. Photorealistic Japanese cinema realism. Silent.
Generate all six shots at 360p in one batch.
```

## 編集（生成後）

- `build_flow13.sh`（shorts-12 と同型）
- 字幕: **年号のみ**（1985年 0-7 / 1995年 7-17 / 2005年 17-22）
- エンド: 「あのころ。」＋「あなたの『あのころ』は何年？」（23-27秒、y=1150）
- 27秒 / 1080×1920 / 30fps / crf21 / BGM 魔王魂
