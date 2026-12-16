# ChatGPT プロンプトレビュー：shorts-17銭湯（2026-12-16）

- 対象: shorts-17/generation/flow_prompts.md（台本レビュー反映後の修正版）
- 経路: Chrome拡張OpenCode browser（tools.browse）でChatGPTに送信
- 会話URL: https://chatgpt.com/c/6b22066a-b458-83e8-9ac1-de4938ed1e9e


展開
ChatGPT の発言:
総合評価
修正してから生成を推奨

6カットの構成は、外観→脱衣所→洗い場→浴槽→牛乳→脱衣所の余韻という流れで成立しています。

ただし、現状のプロンプトには次の問題があります。

銭湯の施設設定がカットごとに曖昧で、別の銭湯に見える可能性がある。

1985年・1995年・2005年の年代差が映像に反映されていない。

Cut 2の番台、Cut 5の冷蔵ケースなど、時代考証上の具体性が不足している。

Cut 4の「水面の波紋が動く」と「カメラ固定・no movement」の指示が矛盾気味。

Cut 5・6の牛乳瓶の形状・位置の連続性が弱い。

360pではラベルや細部の文字が崩れ、意図しない文字らしき模様が発生する可能性がある。

以下、カットごとに確認します。

1. 全カット共通の問題

項目

	

問題

	

修正案




施設の統一感

	

「Same traditional bathhouse」だけでは内装の再現性が弱い

	

タイルの色・床材・木材の色・照明位置を固定




年代設定

	

1985～2005年の違いがほとんど表現されていない

	

各年代の設備・備品を具体的に指定




文字・ロゴ

	

No textだけでは文字状の模様を完全には防げない

	

看板・ラベル・容器・包装を無地と明示




カメラ

	

Staticとmacro、wideなどの指定が混在

	

カメラの高さ・方向・画角を明示




映像品質

	

360pでは細かい文字・タイル模様が崩れやすい

	

細かい模様や微細な装飾を避ける

共通設定に追加したい内容

次の設定を全カットに統一して入れることを推奨します。

プレーンテキスト
Consistent location identity across all six shots:
The same small Japanese neighborhood sento.
Cream-colored square ceramic wall tiles with a dark blue tile border,
slightly worn pale gray tiled floors, dark brown wooden fixtures,
simple traditional interior, warm amber tungsten lighting.
No modern luxury spa design, no hotel bathroom aesthetics.

All visible surfaces, objects, containers and labels must be completely
blank and unmarked.
No readable text, no pseudo-text, no numbers, no symbols,
no brand marks, no watermarks, no signage.
No additional people or animals.

特に、クリーム色のタイル＋濃紺のライン＋濃茶色の木材という3つの視覚的特徴を全カットに持たせると、施設の統一感が出ます。

2. カット別レビュー
Cut 1 — 1985 夕方の銭湯の外観
要修正
bio.site

問題点

煙突のシルエットは銭湯らしさを出せるが、煙突から煙が出ない指定は問題ない。

「plain blank noren」はよいが、生成時に文字や家紋のような模様が出る可能性がある。

外観にタイル・木材・暖色照明という共通設定を入れているが、実際の外壁との整合性が弱い。

1985年の住宅地という時代感が曖昧。現代的な建物や車が混ざる可能性がある。

修正案

外壁を少しくすんだクリーム色のタイルに固定。

のれんは無地の濃紺、文字・模様・紋章なし。

電柱や住宅は1980年代の日本の住宅地らしい簡素な形状に限定。

現代的な看板、LED照明、自動ドア、現代車を禁止。

追加文：

プレーンテキスト
A faded cream-tiled exterior wall, a plain dark navy noren
with absolutely no markings, and a simple wooden entrance.
1980s Japanese residential architecture only.
No modern cars, LED signs, automatic doors or contemporary storefronts.
Cut 2 — 1985 脱衣所の番台と棚
重要修正
ameblo.jp

問題点

「wooden changing room counter」だけでは番台なのか、普通のカウンターなのか不明瞭。

番台の向きや位置が指定されていない。

空の棚だけでは画面が寂しく、銭湯の脱衣所としての情報量が少ない。

Cut 6と同じ脱衣所に見えるための具体的な共通物がない。

修正案

番台を明確に指定します。

プレーンテキスト
A traditional raised wooden sento bandai reception platform,
positioned against the far wall, with a simple wooden counter.
Old-fashioned wooden shoe lockers and open changing shelves
along the side wall.
A plain round wall clock with no visible numbers or markings.
No modern furniture or electronic equipment.

注意点として、壁時計は数字や文字が崩れる可能性があるため、360pでは削除してもよいです。

また、Cut 6との共通性を高めるため、木製ベンチの存在もこのカットで示すと効果的です。

Cut 3 — 1995 洗い場のカランと手桶
要修正
jl-db.nfaj.go.jp

問題点

「Static macro camera」と「repeating taps leading deep into the frame」は、接写と奥行きのある構図が競合する。

1995年という年代を示す特徴が弱い。

「Cool fluorescent light mixed with warm tones」が共通の暖色照明設定とやや矛盾する。

カランの形状や数が不明で、蛇口の異常生成が起こりやすい。

修正案

接写ではなく、洗い場の中景に変更することを推奨します。

プレーンテキスト
A medium-wide view of three simple chrome wall-mounted water taps
with separate hot and cold handles, evenly spaced above
three plain white plastic wash basins.
A repeating row of washing stations extends into the background.
Cream square ceramic wall tiles with a dark blue horizontal border.
1990s Japanese public bathhouse fixtures.

照明は暖色系を維持し、蛍光灯を使用する場合も白っぽくなりすぎないように指定してください。

Cut 4 — 1995 浴槽の水面
要修正
fukujyuen.com

問題点

「gentle ripples」と「Static camera, no movement」は矛盾ではないものの、動きの対象が曖昧。

浴槽の深さを強調すると、極端に深いプールのようになる可能性がある。

浴槽の縁・壁のタイルがCut 3と一致する保証がない。

人物なしの銭湯浴槽は、場合によっては不自然な静止画に見える。

修正案

プレーンテキスト
A close view of the edge of a traditional Japanese tiled bathing tub.
The water surface occupies the lower two-thirds of the frame.
Only very subtle natural ripples move slowly across the water.
The camera remains completely stationary.
Cream square ceramic wall tiles with a dark blue horizontal border.
Warm amber ceiling light reflections gently shimmer on the water.
No dramatic waves, no splashing, no visible drain.

水面だけがわずかに動くように指定すると、静かな余韻が生まれます。

Cut 5 — 2005 瓶牛乳の接写と冷蔵ケース
重要修正
note.com

問題点

「blank white label」は文字の誤生成を誘発する可能性がある。ラベルそのものをなくす方が安全。

2005年の冷蔵ケースの形状・材質が曖昧。

瓶牛乳が何の飲み物なのか、無地だと視聴者に伝わりにくい可能性がある。

牛乳瓶の形状がCut 6と一致する保証がない。

ガラス瓶の反射で、ラベルのような模様が生じる可能性がある。

修正案

ラベルを完全に削除し、瓶の形状で牛乳と認識させます。

プレーンテキスト
One traditional small Japanese glass milk bottle,
clear transparent glass, filled with opaque white milk,
with a narrow neck and a simple rounded shoulder.
No paper label, no printed markings, no cap text.
The bottle stands upright in the foreground.
Behind it, a simple old-fashioned refrigerated display case
with a plain metal frame and clear glass door.
No visible price tags, packaging or product labels.

特に重要なのは、牛乳瓶の形状と中身の白さです。これによって文字やロゴなしでも牛乳と認識させやすくなります。

Cut 6 — 脱衣所全体とベンチ（余韻）
重要修正
smilejapan.jp

問題点

Cut 2と同じ脱衣所という指定が弱い。

Cut 5の牛乳瓶と同一の形状である保証がない。

「far in the frame」では牛乳瓶が小さすぎて認識できない可能性がある。

timelessという指定は、1985～2005年の時間軸と少し曖昧。

ベンチと牛乳瓶だけでは、画面が間延びする可能性がある。

修正案

Cut 2と同じ部屋であることを明確にします。

プレーンテキスト
A wide view of the exact same changing room shown earlier.
The same dark brown wooden bench, the same wooden shelves,
the same cream tiled wall with a dark blue border.
One small clear glass milk bottle filled with opaque white milk
rests upright on the near end of the wooden bench.
The bottle has the same narrow neck and rounded shoulder
as the bottle shown in the previous shot.
The bottle is clearly visible but does not dominate the frame.
Quiet empty changing room, warm amber lighting.

「far in the frame」は削除を推奨します。牛乳瓶が画面の中で認識できる大きさを確保してください。

3. カット間のつながり

現行構成の連続性評価

接続

	

評価

	

問題




1 → 2

	

○

	

外観から脱衣所への移動は自然




2 → 3

	

△

	

番台・脱衣所から洗い場への空間移動が唐突




3 → 4

	

◎

	

洗い場から浴槽への移行は自然




4 → 5

	

△

	

浴槽から牛乳への時間・場所の移動が唐突




5 → 6

	

◎

	

牛乳瓶からベンチへの余韻は自然

最も改善したいのはCut 2→3とCut 4→5です。

おすすめの改善方法は次の通りです。

Cut 2：脱衣所の木製棚・ベンチを映す。

Cut 3：同じ銭湯のクリーム色タイルと紺色ラインを映す。

Cut 4：同じタイルの浴槽を映す。

Cut 5：脱衣所に戻り、冷蔵ケースの牛乳瓶を映す。

Cut 6：Cut 2と同じ脱衣所・ベンチに戻る。

これで視聴者が同じ銭湯の中を移動していると理解しやすくなります。

4. 時代考証上の注意点

年代

	

現状

	

評価・修正




1985

	

煙突・木製番台

	

大きな問題なし。ただし1980年代の住宅地・設備を明示




1995

	

カラン・浴槽

	

年代特有の表現が弱い。1990年代の設備として指定




2005

	

瓶牛乳・冷蔵ケース

	

時代錯誤ではないが、2005年を示す具体的特徴が不足

重要なのは、瓶牛乳は2005年でも成立するということです。現代的なペットボトル飲料や自動販売機を誤って混入させない方が、作品の雰囲気を保てます。

また、1985年・1995年・2005年を年代別に見せる構成なら、Cut 6の「timeless」は意図を明確にした方がよいでしょう。

例えば「2005年の入浴後の静かな脱衣所」とすれば、時間軸が曖昧になりません。

5. 生成前の優先修正リスト

修正チェックリスト

0/9 完了

全カットのタイル・木材・照明を具体的に統一する

最優先

Cut 2の番台の形状・位置を明確にする

高

Cut 3のmacroをmedium-wideに変更する

高

Cut 4の水面だけが動くように指定する

中

Cut 5の牛乳瓶からラベルを完全に削除する

最優先

Cut 5・6の牛乳瓶の形状を統一する

最優先

Cut 2・6の脱衣所の共通家具を統一する

最優先

Cut 6のfar in the frameを削除する

高

全カットの文字・疑似文字・透かし禁止を強化する

最優先
最終判定
現状のまま6カット一括生成は非推奨

特に次の3点は生成前に直してください。

施設の統一感：タイル・木材・照明の具体的な共通設定。

牛乳瓶の統一感：Cut 5とCut 6で同一形状、ラベルなし。

脱衣所の統一感：Cut 2とCut 6で同一の家具・壁・構図上の特徴。

なお、6カット一括生成でも同じ施設が再現される保証はありません。共通設定を入れても、モデルが各カットを独立して解釈する可能性があります。

推奨： まずCut 2・5・6を重点的に修正し、共通の施設設定を全カットに適用してから生成してください。

YouTube Shorts制作の改善レビューに、動画制作高速化ツールも一案あります。
ChatGPT は間違えることがあります。重要な情報は確認してください。
最新の応答




思考
