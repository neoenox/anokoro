# H3 on Google Colab — 実行環境 + クリップ生成

「あのころ。」Shorts第1作『あの団地の、夏の日曜日』用に、
**MiniMax H3（オープンウェイト版）を Google Colab で動かし、制作指示書の8カットを生成する**ための一式です。

## ファイル

| ファイル | 役割 |
|---|---|
| `H3_Colab.ipynb` | Colabノートブック本体（環境構築 → モデルDL → サーバ起動 → 8カット生成 → 後処理） |
| `h3_cuts.json` | カット定義（制作指示書 第5章のH3プロンプトをそのまま収録） |
| `h3_colab.py` | 上記ノートブックのPython版（`%run` やスクリプト実行用） |
| `README.md` | このファイル |

## 何をするか

1. ComfyUI（最新master）を `/content/ComfyUI` に導入
2. `Comfy-Org/MiniMax-H3` から量子化済みモデルを取得（初回 約40〜45GB）
3. ComfyUI をローカルAPIモードで起動
4. `MiniMaxH3ImageToVideo` → サンプリング → `VAEDecode` + `VAEDecodeAudio` → `SaveVideo` のワークフローを
   カットごとに `/prompt` へ投入し、完了を待って回収
5. **生成音声を破棄**し、1080×1920 / H.264 に整えて `clips/` に出力、ZIPにまとめる

## 前提スペック

| 項目 | 要件 |
|---|---|
| GPU | **A100 40GB 推奨**（L4 24GB はVRAMギリギリ、T4 16GB は不可） |
| ディスク | 55GB 以上の空き（`use_drive=True` なら Drive 側に置ける） |
| 時間 | 初回はモデルDLで1時間以上。生成は1カット数分〜十数分の**目安**（実測値ではない） |

> Colab のメニュー **ランタイム → ランタイムのタイプを変更 → ハードウェア アクセラレータ: A100 GPU**

## 手順

1. `H3_Colab.ipynb` を Colab で開く（アップロード or Google Drive 経由）
2. セル1の `CFG` を確認（まずは **`"only_cuts": [1]`** で1本だけ試すのが安全）
3. セルを上から順に実行
4. 最後に `/content/clips/*.mp4` と `h3_clips_YYYYMMDD_HHMM.zip` ができる

## 設定のポイント

| キー | 既定 | 説明 |
|---|---|---|
| `width` / `height` | 768 / 1344 | H3の768短辺キャンバス上限（9:16）。編集で1080×1920へ拡大 |
| `seconds` | 5.0 | 4〜15秒。120フレーム要求は124フレーム（17k+5グリッド）に切り上げ |
| `steps` | 8 | turbo LoRA使用時。T2V/I2Vの推奨は8（4step LoRAなら4） |
| `use_turbo_lora` | True | False で素の20step（遅い） |
| `only_cuts` | [] | `[1]` で1本だけ、`[1,2]` で一部だけ |
| `refs_dir` | /content/refs | `cut1.png` 等を置くと image-to-video（先頭フレーム固定）になる |
| `strip_audio` | True | 生成音声を破棄。「あのころ。」は **SEなし・BGMのみ** のため |
| `scale` | 1080:1920 | `""` で 768×1344 のまま |
| `use_drive` | False | True でモデルを `MyDrive/h3_models` に保存（次回以降DL不要） |
| `unet_file` | "" | 自動。VRAM不足なら `minimax_h3_fl2va_pruned_w6a8.safetensors`（16GB・要 ComfyUI 0.38+）も指定可 |

## モデル構成（自動選択）

| 用途 | ファイル | サイズ |
|---|---|---|
| 拡散モデル | `minimax_h3_fl2va_pruned_int8_convrot`（torch cu13時）/ `..._pruned_fp8_scaled` | 21GB |
| テキストエンコーダ | `qwen3vl_32b_minimax_h3_nvfp4_awq` | 15.7GB |
| 映像VAE | `minimax_h3_video_vae_int8_convrot` / `..._fp16` | 2.8 / 5.2GB |
| 音声VAE | `minimax_h3_audio_vae_fp32` | 0.6GB |
| 高速化LoRA | `minimax_h3_fl2v_turbo_8step_v1.0_comfyui_bf16`（4step時は4step版） | 2.0GB |

## つまずいたとき

- **起動しない / H3ノードが無い** → ComfyUIが古い。セル3の `git pull` を実行してから再起動
- **CUDA out of memory** → `width/height` を 640×1152 に下げる、`seconds` を 4 にする、`unet_file` に w6a8 を指定
- **DLが遅い/途中で切れる** → セル4を再実行（`.incomplete` から再開）。`use_drive=True` で次回以降を短縮
- **int8_convrot でエラー** → `unet_file` を `minimax_h3_fl2va_pruned_fp8_scaled.safetensors` に固定
- **音が残る** → `strip_audio=True`（既定）を確認。ffmpeg の `-an` で落としています

## ライセンス・運用メモ

- モデルは **MiniMax H3 Community License**。商用利用の条件はモデルカードの LICENSE を確認すること
- 生成物はYouTube投稿時に「AI生成コンテンツ」の開示が必要（制作指示書 第7章の方針どおり）
- 生成映像に文字・ロゴを入れない方針はプロンプト側で指定済み（年代テロップは編集工程で付与）
- ローカルの FreeVideo（`127.0.0.1:8188`）は**静止画の基準画像用**。本ノートブックは動画生成用で、別環境として扱う
