# Gemini プロンプトレビュー：shorts-17銭湯（2026-12-16）

- 対象: shorts-17/generation/flow_prompts.md（台本レビュー反映後の修正版）
- 経路: Chrome拡張OpenCode browser（tools.browse）でGeminiに送信

Gemini の回答

レビュー結果と修正案を観点ごとにまとめました。

1. 時代錯誤（1985・1995・2005の設定）

指摘: 各カットに年代指定がありますが、被写体（木造銭湯・木桶・プラスチック桶・瓶牛乳）に年代固有の目印がないため、映像上は年代の変化が伝わりません。また、Cut 3の「クールな蛍光灯（Cool fluorescent light）」は全カット共通の「暖色系照明（amber lighting）」と矛盾し、現代的な無機質さが出るリスクがあります。

修正案: 年代設定をプロンプトの主体にするのではなく、照明と小物の質感の微差で統一感を優先してください（Cut 3は蛍光灯の記述を削除し、暖色系に統一）。

2. 文字やロゴの混入リスク

指摘: 銭湯の「暖簾（noren）」「瓶牛乳のラベル（label）」「冷蔵ケース」「看板（signs）」は、AIが学習データから自動的に文字（ゆ、牛乳、明治/森永風のロゴ、注意書きステッカー）を描画しやすい高リスク要素です。No text だけでは防ぎきれません。

修正案:

Cut 1の暖簾は「無地の濃紺の布（solid dark indigo fabric curtain）」と色・素材で指定し、signs という単語自体を削除します。

Cut 5の瓶牛乳は「ラベルなし（unlabeled clear glass bottle）」とし、蓋は「無地の紙蓋とビニールカバー（plain blank paper cap）」のみに限定します。

3. 構図の明確さ

指摘:

Cut 3: 「マクロ撮影（Static macro camera）」と「奥へ続くカランの列（repeating taps leading deep into the frame）」は画角と被写界深度が矛盾します。

Cut 5: 「冷蔵庫から取り出された（taken from...）」という動作ニュアンスがあると、人がいない指定（No people）と競合し、不自然な手や浮遊する瓶が生成されやすくなります。

Cut 6: 「遠くにある瓶（far in the frame）」は360pの低解像度では潰れて視認できなくなります。

修正案:

Cut 3は Static close-up に統一し、手前の1〜2個のカランと桶にピントを合わせ、奥をボカす構図にします。

Cut 5は「冷蔵ケースの手前の台や木製ベンチの上に置かれた瓶（resting on a wooden counter in front of...）」と静止状態を指定します。

Cut 6は中景（medium wide shot）に変更し、手前〜中景のベンチの端に瓶を配置してシルエットが判別できるようにします。

4. 施設の統一感

指摘: Same traditional bathhouse throughout という指示は、カットごとに独立して生成される動画AI（6本一気生成）では機能しません。AIに「同じ場所」と認識させるには、具体的な色と素材のキーワードを全カットで完全一致させる必要があります。

修正案: 全カット共通の「おまじない」として、具体的な色・素材指定（例：aged cedar wood paneling, small cream-colored square ceramic tiles, warm amber tungsten glow）を全プロンプトの同じ位置にコピペして統一します。また、Cut 6の heavy 35mm grain は他カットの fine 35mm grain から浮くため統一してください。

5. カット間のつながり（8秒×6本の構成）

指摘: すべて「完全固定カメラ（Static camera, no movement）」で8秒間変化がないため、Shortsとしては画面が止まって見え、離脱されやすくなります。また、Cut 1（外観）→ Cut 2（脱衣所）→ Cut 3（洗い場）→ Cut 4（浴槽）→ Cut 5（瓶牛乳）→ Cut 6（脱衣所引き）の流れ自体は王道で美しいですが、各カット内に「時間の経過」を示す微細な動きが必要です。

修正案: カメラは固定のまま、被写体側の微細な動き（Cut 1：暖簾がわずかに風で揺れる、Cut 3：カランから水滴が一滴落ちる、Cut 4：お湯の波紋と光の反射が揺らぐ、Cut 5：冷えた瓶の表面の水滴）を明記し、静止画ではなく「動画である意味」を持たせてください。

修正プロンプト案（要点反映版）

全カット共通の質感指定として aged dark cedar wood, small cream square ceramic tiles, warm amber tungsten light, fine 35mm film grain を組み込んでいます。

Cut 1 — 夕方の銭湯の外観

Plaintext
Vertical 9:16, 360p, 8 seconds, static eye-level shot. Japan, 1985, winter dusk. Exterior of a small traditional wooden neighborhood bathhouse with a tall brick chimney silhouette against a deep blue twilight sky. A plain solid dark indigo fabric noren curtain hangs at the entrance, swaying gently in the evening breeze, warm amber light glowing through frosted glass sliding doors. Aged dark cedar wood, warm amber tungsten light, fine 35mm film grain. Empty quiet residential street, completely blank curtain, no lettering, no logos, no people, no steam. Photorealistic Japanese cinema realism. Silent.


Cut 2 — 脱衣所の番台と棚

Plaintext
Vertical 9:16, 360p, 8 seconds, static eye-level shot. Japan, 1985, winter night. Interior of a quiet traditional bathhouse changing room. A simple aged dark cedar wood counter and empty open wooden cubby shelves, a single plain hinoki wooden bucket resting on the worn polished wooden floor. Aged dark cedar wood, small cream square ceramic tiles on the lower wall, warm amber tungsten light, fine 35mm film grain. Completely empty shelves, no numbers, no text, no logos, no people, no steam. Photorealistic Japanese cinema realism. Silent.


Cut 3 — 洗い場のカランと手桶

Plaintext
Vertical 9:16, 360p, 8 seconds, static close-up shot with shallow depth of field. Japan, 1995, winter night. A row of classic chrome push-lever water taps along a tiled washing wall in a traditional bathhouse, plain pastel yellow plastic buckets placed upside down. A single drop of water falls slowly from the foreground tap into a basin, creating tiny ripples. Aged dark cedar wood, small cream square ceramic tiles, warm amber tungsten light, fine 35mm film grain. Repeating taps softly blurred in the background, no text, no logos, no people, no steam. Photorealistic Japanese cinema realism. Silent.


Cut 4 — 浴槽の水面

Plaintext
Vertical 9:16, 360p, 8 seconds, static low-angle shot just above the bath rim. Japan, 1995, winter night. The calm clear hot water surface of a deep tiled bathhouse tub, gentle ripples and warm amber ceiling-light reflections shimmering slowly across the water. Small cream square ceramic tiles on the wall behind, aged dark cedar wood upper wall, warm amber tungsten light, fine 35mm film grain. No steam, no mirror, no text, no logos, no people. Photorealistic Japanese cinema realism. Silent.


Cut 5 — 瓶牛乳の接写と冷蔵ケース

Plaintext
Vertical 9:16, 360p, 8 seconds, static close-up shot with shallow depth of field. Japan, 2005, winter night. A single unlabeled clear glass milk bottle filled with white milk and a plain blank paper cap, condensation droplets on the cold glass, resting on a wooden ledge. Softly blurred glass-door beverage cooler glowing gently in the dark changing room background. Aged dark cedar wood, small cream square ceramic tiles, warm amber tungsten light, fine 35mm film grain. Completely blank bottle and cooler, no text, no logos, no people, no steam. Photorealistic Japanese cinema realism. Silent.


Cut 6 — 脱衣所とベンチ（余韻）

Plaintext
Vertical 9:16, 360p, 8 seconds, static medium-wide shot. Japan, winter night, timeless. Quiet bathhouse changing room after bathing. An empty glass milk bottle with a plain blank cap rests on the near edge of a worn wooden bench in the foreground, looking out toward the empty changing room with aged dark cedar wood walls, small cream square ceramic tiles, and warm amber tungsten light casting long quiet shadows. Fine 35mm film grain. No text, no logos, no people, no steam. Photorealistic Japanese cinema realism. Silent.

次のステップとして、制作を進めるためのサポートが可能です：
動画編集時のトランジションやSE（環境音）の構成案を作成する
文字混入を防ぐためのネガティブプロンプト表現を強化する
他の銭湯モチーフ（富士山の壁画・体重計など）の差し替え案を作る
