# OPERATIONS — あのころ。 制作オペレーション正本

 shorts-03 制作（2026-12-04）で確立した手順。**失敗を繰り返さないための必読ファイル。**

## 1. FreeVideo での動画生成（必ず Agent API を使う）

**UI（ブラウザ）の自動操作・手動操作は使わない。** 2026-12-04 に UI 操作で3連続失敗（誤キャンセル・誤解像度・画像プロンプトの動画化で24分浪費）した末に API を発見。API なら一発で安定する。

- エンドポイント: `http://127.0.0.1:8188/freevideo/agent/v1`
- 認証: `Authorization: Bearer <E:\FreeVideo\runtime\FreeVideo-engine\agent\token の中身>`
- 仕様: `GET /freevideo/agent/v1/guide`（プロンプト規約）, `GET /schema`（ジョブスキーマ）, `GET /openapi.json`
- 生成ジョブ: `POST /jobs` `{"kind":"generate","prompt":"...","width":544,"height":960,"seconds":5.0,"seed":N,"quality":"light","label":"..."}`
  - **width/height と aspect/megapixels は併用不可**（両方送ると 422）。短編は shorts-02/03 と同じ 544×960・5.0秒・light・固定seed が実績値
  - `media.first` に画像を入れると Image-to-Video（i2va）になる。構図を揃えたい場合のみ使う
- ジョブ監視・DL・VLM-QC は **`tools/fv.py`** を使う:
  - `python tools/fv.py submit prompt.txt <label> --seed N` → job_id が返る
  - `python tools/fv.py watch <job_id> out.mp4 --qc` → 完了待ち→DL→VLM自動検査
  - `python tools/fv.py jobs` / `status` でキュー確認
- 8カット分をまとめて submit すればキューが直列で処理される（1本約6〜9分）。**GPUは1ジョブずつ**なので他の生成と競合しないよう queue を確認してから投入
- VLM-QC（`kind:"vlm"`、Qwen3-VL）に「文字/ロゴ/モダン物/破綻」の4項目を聞く定型質問を `tools/fv.py` に内蔵。各カット生成直後に `--qc` で回す

### Google Flow（2026-12-09 以降の本線）

映像生成は **Google Flow（Omni系）** を本線にする。FreeVideo / H3 はフォールバック。
プロンプトは `shorts-10/generation/flow_prompts.md` の体裁（クレジット計算 → カット表 → Plate → カット別英文 → ループ → 編集 → チェックリスト）で作る。

- 実測: 6秒 = 約6cr（360p）／出力は **24fps**／音声トラックに環境音が乗る（破棄前提）
- 360pは構図・年代の検証用。**出荷は1080p再生成後**
- 生成順は Plate 4枚 → **Cut1 だけで撤退判断（6cr）** → 残り。一括投入しない
- 09の実測で効かなかったこと: Ingredients は部屋を固定しない／「文字なし」の指示は効くが文字が乗る物を出せば必ず出る／湯気は煙になる／機器のベゼルにロゴが湧く

## 2. H3 のブランド描画癖（重要）

「No brand logos」と文章で書いても、**自販機→コカコーラ、店→実在ロゴ**を描きがち（cut5で3テイク連続失敗）。対策は**構図で物を見せない**こと：

- 商業物（自販機・看板・商品棚）の**前面をカメラから背ける／画面外に出す**
- 「〜の側面のみ見える」「前面は別方向を向いている」と LOCATION/CAMERA に明記
- ロゴが消えても物が「白い箱」に見えるトレードオフはあり得る → 人間レビューで許容判断

## 3. ffmpeg / ffprobe

PATHに無い。**Streamlink同梱を使う**:

```
FF="/c/Users/neoen/AppData/Local/Programs/Streamlink/ffmpeg/ffmpeg.exe"
```

ffprobe は同フォルダに無い。尺・ストリーム確認は `ffmpeg -i` で代替可。yt-shorts-kit の `ytkit.ffmpeg_tools` は `FFMPEG` 環境変数で上書き指定できる。

## 4. 編集（shorts-02/03 共通パターン）

- カット尺: 導入2秒＋中5秒×6＋余韻6秒（フレーム保持）= 38秒
- 1080×1920 / fps=30 / libx264 crf18 / yuv420p
- オーバーレイは PIL で 1080×1920 RGBA PNG を事前生成（白文字＋黒縁取り、YuGothB.ttc/YuGothM.ttc）→ ffmpeg overlay でフェードイン/アウト
- shorts-03 の実装: `shorts-03/generation/make_overlays.py`, `build_v1.sh`（v2はnote除去版、フィルタから o5 を抜いただけ）
- BGM: 魔王魂「ピアノ20（移りゆく景色）」のトリム済み `shorts-02/generation/audio_bgm_v7.wav`（38秒）をそのまま mux で再利用可。-14.1 LUFS / TP -1.5 がチャンネル基準

## 5. 音声の扱い（未解決事項）

- shorts-02以降は**生成音声を捨ててBGMのみ**で出荷（shorts-03も同判断）
- 生成音声に声・不自然音が無いかのQC手段は未整備。環境音を入れたい場合は FreeVideo の editor project + `stems`/`voice_lines` API で dialogue stem が無音か機械判定するのが本命（未検証）
- 試聴QCなしに環境音ベッドを採用しないこと

## 6. Google AIレビュー（時間方向QC・shorts-04で確立）

VLM単一フレームQCでは「人体が設備を貫通する」「体が浮く」「背景人物が溶ける」等の**時間方向アーティファクトを検出できない**。完成版を google.com/ai（AIモード）にアップして全編レビューさせると、タイムスタンプ付きで検出できる。shorts-04ではこれが最も有効なQCだった。

手順（**opencode browse.* を使う**。グローバルルール: ブラウザ操作は opencode browser。playwright-mcp は使わない — shorts-05で移行済み）:

1. 動画を ASCII 名でコピー（例: `shorts05_v2.mp4`）し、`C:\Users\neoen\AppData\Local\Temp\` にもコピー（browse.upload の許可ルートは Temp 配下のみ。E:\ 直下は拒否される）
2. `opencode run --auto "<レビュー依頼プロンプト>"` でエージェントに委譲。browse.navigate → google.com/ai → 「ファイルとツールを追加」→「ファイルを追加」→ browse.upload で mp4 をアップロード
3. テキストボックスにチェック依頼を入力 → 送信。アップロード完了まで数分、回答生成に約4分
4. 回答はタイムスタンプ付きの指摘として返る。opencode が全文を報告する

質問テンプレ（shorts-05 v2実績・時代考証込み版）: 「画面上の白文字テロップは意図的な編集なので無視。映像部分の全編をチェック: 1)人体のすり抜け・浮遊・消失（タイムスタンプ付き）2)手足・顔の破綻・余分な指 3)背景の溶解・消失 4)ロゴ・ブランド名・文字 5)時代考証（各年代シーンの機器が時代に合うか・カット間の矛盾）"

注意: Google AIの指摘には「判読不能なロゴ風マーク」「カット間の部屋向き反転・服装変化」等の軽微なものが含まれる。構造破綻・判読可能なロゴ・時代逆行がなければ許容してよい。回答の「テロップが現代的」等は意図的デザインとして除外。

### 商業施設・看板のロゴ対策（shorts-08で確立・2026-12-07）

「商店街・コンビニ・買い物」系のテーマでは、プロンプトに「No readable text / No brand logos」と書いても H3 は看板・商品棚・レシート・カードに実在ロゴ（7-Eleven、Coca-Cola、NEC、UnionPay）や判読可能な文字を描きがち。shorts-08 では初回8カット中6カット、再生成後も5カットでロゴが検出された。

**唯一確実な対策は「商業物を構図から排除する」こと**：
- 店先・看板・商品棚・レジ・カードを一切映さず、壁・路面・空だけを映す
- 具体的には「The camera faces only a plain blank wall, a paved sidewalk, and a single street lamp. No storefronts, no shop signs, no logos, no text, no readable characters anywhere.」
- 手元を映す場合も「手のひらと硬貨だけ」に絞り、文字が乗る媒体（カード、レシート、商品パッケージ）を画面外に出す
- 「plain unbranded」の強調だけでは不安定（shorts-05の教訓と同じ）

→ テーマ選定時に「ロゴが必然的に登場する商業施設」を避けるか、構図を最初から「壁・空・小道具のみ」に設計する。

### H3のロゴ・機器描画の教訓（shorts-05で追加）

- H3はモニタ/ゲーム機/プリンタのベゼルに**実在しそうなブランドロゴを平気で描く**（Sega Genesis, HP, Lenovo, Samsung が実際に出た）。文章で「no brand logos」と書いても防げないことがある
- 対策の優先順位: (1) **機器を構図から排除**（最も確実。cut6/7はモニタを映さずプリンタ＋携帯だけにしたら解決）(2) カメラを機器の後ろ側にする (3) 「plain blank bezels, no logos」の強調（効果は不安定）
- 時代考証が要になる機器（1995=CRT / 2005=液晶）でH3が逆のものを出す場合も同じ — **その機器自体を映さない構図に変える**のが再生成ループを抜ける近道

## 7. アップロード

```
cd E:\syowa\anokoro\scripts
python yt_api_anokoro.py upload <video.mp4> <upload_meta.json>
```

- `publish_at: null` → private で上がる（公開予約は人間がStudioで設定）
- `contains_synthetic_media: true` でAI開示フラグON
- 認証: `secrets/token.json`（`python yt_api_anokoro.py whoami` で確認、チャンネル UCBQ8nx5q0_P9NrtStUkSTEg）
- 公開・予約の最終判断は常に人間

## 8. 制作フロー（shorts-04 実績・推奨）

1. 制作指示書（企画・カット割・プロンプト・年代考証）
2. `tools/fv.py submit` ×8（プロンプトは指示書から抽出して prompts.json 化）
3. `tools/fv.py watch --qc` で各カットDL＋VLM検査 → 不合格カットのみ seed/構図を変えて再生成
4. 全カット揃ったら編集（make_overlays → build → BGM mux）
5. カット境界はフレーム差分（MAD）で検証、テロップ帯は画素確認
6. **Google AIレビュー**（§6）で時間方向の破綻を検出 → 該当カットは**動作を単純化**して再生成（light品質では顔ディテールのぼやけは残るが、構造破綻は回避可能）
7. 投稿文.md + upload_meta.json 作成 → 人間レビュー → アップロード

## 9. 既知の落とし穴

- **基準画像工程は現状スキップ運用**（構図一致は不要と判断済み）。必要になった場合は `shorts-01/H3画像生成手順.md` を参照（9:16・4M=1536×2752 の実績あり）。画像生成も Agent API の `kind:"image"` で可能（`tools/fv.py` は動画用だが同API）
- FreeVideo の UI 表示と API ジョブは別系統。UIで見える「VideoCreate」は API の generate ジョブとは限らない
- 動画ファイル名に日本語を使うと環境によって再生できないことがあった → `shorts03_v2.mp4` のようなASCII名コピーを作って渡す

## 10. Google Flow（Veo系）を使う場合（2026-12-09 shorts-09 検証）

予算がクレジット制。**カット数を決める前に「1本=何cr・総予算・リテイク枠」を確定する。**

- shorts-09の実例: 6秒=6cr / 予算50cr。8カット(48cr)はリテイク0で破綻し、**6カット(36cr)＋リテイク2回**を採用した
- 出力は 360×640 / 6.04秒 / **24fps** / 音声AAC付き → 既存パイプライン(30fps)へは `fps=30` 変換が必要
- 音声はデジタル無音ではない（max -15.5dB）。音声トラックは破棄する
- **Ingredients to Video は部屋を固定しない**（実測: Cut1/5/6が別々の教室になった）。3年代の同一性は構図・画角の設計と編集で担保する
- 文字・ブランドは指示しても出る（牛乳パックに判読可能な「牛乳」）。**読める媒体（パック・ラベル・掲示物）を構図から外す**のが唯一安定（§2と同じ結論）
- **湯気は煙として描かれる**（渦を巻く塊）。給食・飲み物のカットでは湯気を書かない
- 360p→1080pは3倍アップスケール。`lanczos + 軽シャープ + グレイン(alls=3/crf21)` で27秒約8MB。`alls=5/crf18` は112MBになるので不可
- **プロンプトの解像度は実出力に合わせる**（`360x640`）。`1080x1920` と書いても出力は変わらない（shorts-11 で実証）。1080pは編集側の工程
- 6秒生成→5秒使用だと前後トリムが0.5秒しかない。動作は「very slowly」で指定する

## 11. 制作プロセスの失敗パターン（2026-12-09）

- **正本は1本。** 状況が変わったら既存ファイルを直接編集する。`*_paste_ready.md` のような派生ファイルを作ると、どれが正しいか分からなくなる（実際に3本併存させた）
- **「変えた」と言う前に実物を確認する。** diff や grep で差分を示せないなら「変わった」と言わない
- **制約（予算・尺・解像度・クレジット）を最初に確定**してから構成を組む。後から制約を知ると全部作り直しになる
- 確認していない効果を断定しない（「Ingredientsで構図が揃う」と書いたが実測で否定された）
- Google AIレビューは指摘の因果も検証する（「字幕が先行」は実際は「字幕が先に消えていた」だった）

## 12. フックと連続性のルール（2026-12-10）

shorts-10〜12 のレビューで3作品連続して同じ指摘が出たため、制作ルールとして固定する。

- **冒頭2秒に「急な動き」を入れる**。静止した引きのカットで始めると配信が伸びない
- **カットは「屋外」か「手元・卓上のアップ」に限定**し、部屋全体を見せない。Flowはカット間で部屋・照明が必ず不連続になるため
- **湯気・炎を書かない**。湯気は煙、ローソクの炎は巨大化する
- **キーワード字幕は映像とのズレを生む**（shorts-12で3箇所修正）。年号のみを基本とする（検討中）
- 字幕が白背景に重なるときは縁を太くする（白文字＋白いクリームで可読性が落ちる）
