# H3 on Google Colab — auto-generated from H3_Colab.ipynb
# Colab: ランタイム -> A100 GPU を選び、このファイルを %run h3_colab.py でも実行できます。
# セル単位で止めたい場合は H3_Colab.ipynb を使ってください。

# ======================================================================
# # MiniMax H3 を Google Colab で動かしてクリップを作る
# 
# **あのころ。 / Shorts第1作「あの団地の、夏の日曜日」用の H3 実行環境**
# 
# このノートブックは、Google Colab に MiniMax H3（オープンウェイト版）の実行環境を作り、
# `制作指示書.md` 第5章の H3 プロンプトで 8カットを順番に生成して、
# 編集用クリップ（9:16 / 音声なし）まで自動で仕上げます。
# 
# ## 前提
# - **Colab Pro / A100 40GB 以上を推奨**（L4 24GB はギリギリ、T4 16GB は不可）
# - 初回は**モデル約40〜45GBのダウンロード**が入るため、1時間以上かかります
# - ディスクは 55GB 以上の空きが必要（`use_drive=True` で Drive に置けば次回以降は再取得なし）
# 
# ## 使い方
# 1. メニュー **ランタイム → ランタイムのタイプを変更 → ハードウェア アクセラレータ: A100 GPU**
# 2. 上から順にセルを実行（Shift+Enter）
# 3. 最後に `clips/*.mp4` と ZIP ができます
# 
# > 生成される音声は破棄します（「あのころ。」の仕様：SEなし・BGMのみ）。

# ======================================================================
# ## 1. 設定

#@title 1) 設定（ここだけ編集すればOK）
import os, sys, json, time, math, shutil, subprocess, glob
from pathlib import Path

CFG = {
    # --- 映像仕様 ---
    "width": 768,            # 9:16 は 768 x 1344（H3の768短辺キャンバス上限）
    "height": 1344,
    "seconds": 5.0,          # 4〜15秒。5.0 は 124フレーム（5.17秒）に自動スナップ
    "steps": 8,              # turbo LoRA 使用時のステップ数（8 = 8step LoRA / 4 = 4step LoRA）
    "sampler": "res_multistep",
    "scheduler": "simple",
    "use_turbo_lora": True,  # False にすると素の20step（遅い・Colabでは非推奨）
    "unet_file": "",         # 空=自動。例: "minimax_h3_fl2va_pruned_w6a8.safetensors"（要 ComfyUI 0.38+）
    "seed_base": 20261203,

    # --- 実行対象 ---
    "only_cuts": [],         # [] = 全8カット / 例: [1] で1本だけ試す
    "refs_dir": "/content/refs",   # 先頭フレーム画像（任意）: cut1.png, cut2.png ... を置く

    # --- 出力 ---
    "strip_audio": True,     # 生成音声を破棄（BGMのみ運用）
    "scale": "1080:1920",    # "" にすると 768x1344 のまま
    "crf": 18,
    "use_drive": False,      # True でモデルを Drive に保存（次回以降の再DLを回避）
    "drive_model_dir": "/content/drive/MyDrive/h3_models",

    # --- パス ---
    "comfy_dir": "/content/ComfyUI",
    "raw_dir": "/content/clips_raw",
    "out_dir": "/content/clips",
    "port": 8188,
}

for k in ("raw_dir", "out_dir"):
    Path(CFG[k]).mkdir(parents=True, exist_ok=True)
print("設定OK");

#@title 2) 環境チェック（GPU / VRAM / ディスク）
import torch, shutil

if not torch.cuda.is_available():
    raise SystemExit("GPU が見つかりません。ランタイム > ランタイムのタイプを変更 > GPU (A100推奨) を選んでください。")

props = torch.cuda.get_device_properties(0)
GPU = torch.cuda.get_device_name(0)
VRAM = props.total_memory / 1e9
CUDA = torch.version.cuda or "?"

print("GPU :", GPU)
print("VRAM: %.1f GB" % VRAM)
print("CUDA: %s / torch %s" % (CUDA, torch.__version__))

du = shutil.disk_usage("/content")
print("disk: %.1f GB free / %.1f GB total" % (du.free / 1e9, du.total / 1e9))

if VRAM < 24:
    print()
    print("[警告] VRAM 24GB 未満です。量子化版でも重みが20GB超のため、OOM か極端に遅くなる可能性が高いです。")
    print("       Colab Pro の A100 (40GB) を推奨します。")
if du.free < 55e9:
    print()
    print("[警告] 空きディスクが55GB未満です。use_drive=True にするか不要ファイルを消してください。")

# ======================================================================
# ## 2. 環境構築（ComfyUI + モデル）

#@title 3) ComfyUI 本体の取得
import subprocess, sys, os
from pathlib import Path

COMFY = Path(CFG["comfy_dir"])

def sh(cmd, check=True):
    print("$", cmd)
    p = subprocess.run(cmd, shell=True, check=False)
    if check and p.returncode != 0:
        raise RuntimeError("コマンド失敗: " + cmd)
    return p

if not (COMFY / "main.py").exists():
    sh("git clone --depth 1 https://github.com/comfyanonymous/ComfyUI.git %s" % COMFY)
else:
    sh("git -C %s pull --ff-only" % COMFY, check=False)

sh('"%s" -m pip install -q -r %s/requirements.txt' % (sys.executable, COMFY))
sh('"%s" -m pip install -q "huggingface_hub[hf_transfer]"' % sys.executable)
os.environ["HF_HUB_ENABLE_HF_TRANSFER"] = "1"

sh("git -C %s rev-parse --short HEAD" % COMFY, check=False)
print("ComfyUI ready");

#@title 4) モデルのダウンロード（初回 約40〜45GB）
import os, shutil
from pathlib import Path

os.environ["HF_HUB_ENABLE_HF_TRANSFER"] = "1"
from huggingface_hub import hf_hub_download

REPO_ID = "Comfy-Org/MiniMax-H3"

# int8_convrot は torch cu13 系でのみ使える。それ以外は fp8_scaled。
CU13 = bool(torch.version.cuda) and torch.version.cuda.startswith("13")
print("int8_convrot 使用可否 (torch cu13):", CU13)

LORA_FILE = ("minimax_h3_fl2v_turbo_4step_v1.0_768p_comfyui_bf16.safetensors"
             if CFG["steps"] <= 4 else
             "minimax_h3_fl2v_turbo_8step_v1.0_comfyui_bf16.safetensors")

UNET_FILE = CFG.get("unet_file") or ("minimax_h3_fl2va_pruned_int8_convrot.safetensors"
                                     if CU13 else "minimax_h3_fl2va_pruned_fp8_scaled.safetensors")

MODELS = {
    "unet": "diffusion_models/" + UNET_FILE,
    "clip": "text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors",
    "video_vae": "vae/" + ("minimax_h3_video_vae_int8_convrot.safetensors"
                           if CU13 else "minimax_h3_video_vae_fp16.safetensors"),
    "audio_vae": "vae/minimax_h3_audio_vae_fp32.safetensors",
    "lora": "loras/" + LORA_FILE,
}

SIZE_GB = {
    "minimax_h3_fl2va_pruned_int8_convrot.safetensors": 21.0,
    "minimax_h3_fl2va_pruned_fp8_scaled.safetensors": 21.0,
    "qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors": 15.7,
    "minimax_h3_video_vae_int8_convrot.safetensors": 2.8,
    "minimax_h3_video_vae_fp16.safetensors": 5.2,
    "minimax_h3_audio_vae_fp32.safetensors": 0.6,
    "minimax_h3_fl2v_turbo_8step_v1.0_comfyui_bf16.safetensors": 2.0,
    "minimax_h3_fl2v_turbo_4step_v1.0_768p_comfyui_bf16.safetensors": 2.0,
}

COMFY = Path(CFG["comfy_dir"])

if CFG["use_drive"]:
    from google.colab import drive
    if not Path("/content/drive/MyDrive").exists():
        drive.mount("/content/drive")
    MODELS_ROOT = Path(CFG["drive_model_dir"])
    MODELS_ROOT.mkdir(parents=True, exist_ok=True)
    (COMFY / "extra_model_paths.yaml").write_text(
        "h3_drive:" + chr(10)
        + "  base_path: " + str(MODELS_ROOT) + chr(10)
        + "  diffusion_models: diffusion_models" + chr(10)
        + "  text_encoders: text_encoders" + chr(10)
        + "  vae: vae" + chr(10)
        + "  loras: loras" + chr(10), encoding="utf-8")
else:
    MODELS_ROOT = COMFY / "models"

need = 0.0
for rel in MODELS.values():
    if not (MODELS_ROOT / rel).exists():
        need += SIZE_GB.get(Path(rel).name, 21.0)
free = shutil.disk_usage("/content").free / 1e9
print("追加DL 約%.1fGB / 空き %.1fGB" % (need, free))
if need > free - 5:
    raise SystemExit("ディスク不足です。use_drive=True にするか不要ファイルを削除してください。")

for key, rel in MODELS.items():
    dst = MODELS_ROOT / rel
    if dst.exists() and dst.stat().st_size > 1e8:
        print("[skip]", rel)
        continue
    print("[get ] %s  (約%.1fGB)" % (rel, SIZE_GB.get(Path(rel).name, 21.0)))
    hf_hub_download(repo_id=REPO_ID, filename=rel, local_dir=str(MODELS_ROOT))
    print("[done]", rel)

print("モデル準備完了");

# ======================================================================
# ## 3. サーバ起動

#@title 5) ComfyUI サーバを起動
import subprocess, sys, time, requests
from pathlib import Path

BASE = "http://127.0.0.1:%d" % CFG["port"]

def stop_server():
    subprocess.run("pkill -f 'main.py --listen 127.0.0.1'", shell=True, check=False)
    time.sleep(3)

def start_server():
    log = open("/content/comfyui.log", "w", encoding="utf-8")
    cmd = [sys.executable, "main.py",
           "--listen", "127.0.0.1",
           "--port", str(CFG["port"]),
           "--disable-auto-launch",
           "--preview-method", "none"]
    print("$", " ".join(cmd))
    return subprocess.Popen(cmd, cwd=CFG["comfy_dir"], stdout=log, stderr=subprocess.STDOUT)

def wait_ready(timeout=900):
    t0 = time.time()
    while time.time() - t0 < timeout:
        try:
            if requests.get(BASE + "/system_stats", timeout=5).ok:
                return True
        except Exception:
            pass
        time.sleep(3)
    return False

stop_server()
PROC = start_server()

if not wait_ready():
    print(Path("/content/comfyui.log").read_text(encoding="utf-8", errors="replace")[-5000:])
    raise SystemExit("ComfyUI の起動に失敗しました（上のログ参照）")

h3 = requests.get(BASE + "/object_info/MiniMaxH3ImageToVideo", timeout=30).json()
if "MiniMaxH3ImageToVideo" not in h3:
    raise SystemExit("このComfyUIにはH3ノードがありません。git pull で最新版にしてください。")

ver = requests.get(BASE + "/system_stats", timeout=10).json().get("system", {}).get("comfyui_version", "?")
print("ComfyUI ready:", ver);

# ======================================================================
# ## 4. カット定義

CUTS_JSON = r'''{
  "project": "あのころ。 Shorts第1作「あの団地の、夏の日曜日」",
  "source": "E:/syowa/anokoro/shorts-01/制作指示書.md 第5章 H3プロンプト",
  "note": "H3で1カットずつ生成する。音声は生成後に破棄し、BGMのみ別途合成する。",
  "cuts": [
    {
      "id": 1,
      "year": "1985",
      "slug": "window",
      "title": "窓辺・手で窓を開ける",
      "camera": "Static",
      "prompt": "Create a cinematic, photorealistic video of everyday life in Japan. FORMAT: Vertical 9:16 for YouTube Shorts. Natural cinematic lighting. Realistic Japanese architecture, streets, furniture and everyday objects. Calm, observational camera movement. No narration. No dialogue. No subtitles. No visible text. No logos or watermarks. ERA: 1985. LOCATION: The living room of a fictional apartment in Midorigaoka Housing Estate, a five-story 1972-built concrete danchi with 2DK layout, camera positioned at the living room entrance facing the window and the central courtyard, with the balcony, the neighboring building and the laundry line visible in the same fixed framing across all eras. SEASON AND TIME: Summer, clear early Sunday morning, around 7 a.m., soft sunlight through the window. SUBJECT: A Japanese woman in her thirties in a simple 1980s short-sleeved cotton blouse and loose slacks, standing beside the window, her hand on the aluminum sliding window frame. ACTION: She slides the window open with one hand. CAMERA: Static. VISUAL STYLE: Photorealistic Japanese cinematic realism. Natural colors, realistic shadows and atmospheric depth. Avoid excessive sepia or artificial film damage. HISTORICAL ACCURACY: 1980s aluminum window frames, simple cotton clothing, no modern smartphones, no modern vehicles, no modern signage, no objects from later decades. RESTRICTIONS: No readable text. No brand logos. No recognizable copyrighted characters. No exaggerated facial expressions. No unnatural body movement. No sudden object changes. No camera shake. No narration or spoken words."
    },
    {
      "id": 2,
      "year": "1985",
      "slug": "barley_tea",
      "title": "座卓・麦茶を一口",
      "camera": "Static",
      "prompt": "Create a cinematic, photorealistic video of everyday life in Japan. FORMAT: Vertical 9:16 for YouTube Shorts. Natural cinematic lighting. Realistic Japanese architecture, streets, furniture and everyday objects. Calm, observational camera movement. No narration. No dialogue. No subtitles. No visible text. No logos or watermarks. ERA: 1985. LOCATION: The living room of a fictional apartment in Midorigaoka Housing Estate, a five-story 1972-built concrete danchi with 2DK layout, camera positioned at the living room entrance facing the window and the central courtyard, with the balcony, the neighboring building and the laundry line visible in the same fixed framing across all eras. SEASON AND TIME: Summer, clear Sunday morning, around 9 a.m., gentle daylight from the window. SUBJECT: A low wooden family table with a plastic fruit bowl, a folded newspaper and a glass of barley tea on a coaster, with the window and courtyard beyond. ACTION: A hand reaches in and lifts the glass of barley tea from the table. CAMERA: Static. VISUAL STYLE: Photorealistic Japanese cinematic realism. Natural colors, realistic shadows and atmospheric depth. Avoid excessive sepia or artificial film damage. HISTORICAL ACCURACY: 1980s wooden table, plastic bowl, paper newspaper, simple glass, no modern smartphones, no modern vehicles, no modern signage, no objects from later decades. RESTRICTIONS: No readable text. No brand logos. No recognizable copyrighted characters. No exaggerated facial expressions. No unnatural body movement. No sudden object changes. No camera shake. No narration or spoken words."
    },
    {
      "id": 3,
      "year": "1985",
      "slug": "ice",
      "title": "台所・氷をグラスに",
      "camera": "Static",
      "prompt": "Create a cinematic, photorealistic video of everyday life in Japan. FORMAT: Vertical 9:16 for YouTube Shorts. Natural cinematic lighting. Realistic Japanese architecture, streets, furniture and everyday objects. Calm, observational camera movement. No narration. No dialogue. No subtitles. No visible text. No logos or watermarks. ERA: 1985. LOCATION: The kitchen of the same fictional apartment in Midorigaoka Housing Estate, a five-story 1972-built concrete danchi with 2DK layout, a separate angle facing the old sink and refrigerator area of the same 1985 home. SEASON AND TIME: Summer, clear Sunday morning, around 9 a.m., soft daylight from the kitchen window. SUBJECT: A Japanese woman in her thirties in a simple 1980s short-sleeved cotton blouse and loose slacks, standing at the kitchen sink with a metal ice tray and a clear glass. ACTION: She drops a single ice cube from the tray into the glass. CAMERA: Static. VISUAL STYLE: Photorealistic Japanese cinematic realism. Natural colors, realistic shadows and atmospheric depth. Avoid excessive sepia or artificial film damage. HISTORICAL ACCURACY: 1980s metal ice tray, old-fashioned refrigerator, plain glass, simple cotton clothing, no modern smartphones, no modern vehicles, no modern signage, no objects from later decades. RESTRICTIONS: No readable text. No brand logos. No recognizable copyrighted characters. No exaggerated facial expressions. No unnatural body movement. No sudden object changes. No camera shake. No narration or spoken words."
    },
    {
      "id": 4,
      "year": "1995",
      "slug": "remote",
      "title": "居間・リモコンを取る",
      "camera": "Static",
      "prompt": "Create a cinematic, photorealistic video of everyday life in Japan. FORMAT: Vertical 9:16 for YouTube Shorts. Natural cinematic lighting. Realistic Japanese architecture, streets, furniture and everyday objects. Calm, observational camera movement. No narration. No dialogue. No subtitles. No visible text. No logos or watermarks. ERA: 1995. LOCATION: The living room of a fictional apartment in Midorigaoka Housing Estate, a five-story 1972-built concrete danchi with 2DK layout, camera positioned at the living room entrance facing the window and the central courtyard, with the balcony, the neighboring building and the laundry line visible in the same fixed framing across all eras. SEASON AND TIME: Summer, clear Sunday morning, around 10 a.m., bright daylight from the window. SUBJECT: A compact 1990s CRT television with a rabbit-ear antenna on a low wooden stand, a remote control resting on the table, with the same window and courtyard beyond. ACTION: A hand reaches in and picks up the remote control from the table. CAMERA: Static. VISUAL STYLE: Photorealistic Japanese cinematic realism. Natural colors, realistic shadows and atmospheric depth. Avoid excessive sepia or artificial film damage. HISTORICAL ACCURACY: 1990s CRT television, rabbit-ear antenna, bulky plastic remote control, no flat-screen TV, no modern smartphones, no modern vehicles, no modern signage, no objects from later decades. RESTRICTIONS: No readable text. No brand logos. No recognizable copyrighted characters. No exaggerated facial expressions. No unnatural body movement. No sudden object changes. No camera shake. No narration or spoken words."
    },
    {
      "id": 5,
      "year": "1995",
      "slug": "fridge",
      "title": "台所・冷蔵庫を開ける",
      "camera": "Static",
      "prompt": "Create a cinematic, photorealistic video of everyday life in Japan. FORMAT: Vertical 9:16 for YouTube Shorts. Natural cinematic lighting. Realistic Japanese architecture, streets, furniture and everyday objects. Calm, observational camera movement. No narration. No dialogue. No subtitles. No visible text. No logos or watermarks. ERA: 1995. LOCATION: The kitchen of the same fictional apartment in Midorigaoka Housing Estate, a five-story 1972-built concrete danchi with 2DK layout, a separate angle facing the same kitchen refrigerator and sink area of the same 1995 home. SEASON AND TIME: Summer, clear Sunday morning, around 10 a.m., soft daylight from the kitchen window. SUBJECT: A Japanese woman in her forties in a simple 1990s short-sleeved blouse and comfortable slacks, standing in front of a 1990s white refrigerator with a magnetic note pad. ACTION: She opens the refrigerator door with one hand. CAMERA: Static. VISUAL STYLE: Photorealistic Japanese cinematic realism. Natural colors, realistic shadows and atmospheric depth. Avoid excessive sepia or artificial film damage. HISTORICAL ACCURACY: 1990s white refrigerator, simple 1990s clothing, no modern smartphones, no modern vehicles, no modern signage, no objects from later decades. RESTRICTIONS: No readable text. No brand logos. No recognizable copyrighted characters. No exaggerated facial expressions. No unnatural body movement. No sudden object changes. No camera shake. No narration or spoken words."
    },
    {
      "id": 6,
      "year": "2005",
      "slug": "lcd_tv",
      "title": "居間・液晶テレビの前",
      "camera": "Static",
      "prompt": "Create a cinematic, photorealistic video of everyday life in Japan. FORMAT: Vertical 9:16 for YouTube Shorts. Natural cinematic lighting. Realistic Japanese architecture, streets, furniture and everyday objects. Calm, observational camera movement. No narration. No dialogue. No subtitles. No visible text. No logos or watermarks. ERA: 2005. LOCATION: The living room of a fictional apartment in Midorigaoka Housing Estate, a five-story 1972-built concrete danchi with 2DK layout, camera positioned at the living room entrance facing the window and the central courtyard, with the balcony, the neighboring building and the laundry line visible in the same fixed framing across all eras. SEASON AND TIME: Summer, clear Sunday afternoon, around 3 p.m., warm daylight from the window. SUBJECT: A Japanese man in his thirties in a simple 2000s polo shirt and casual trousers, sitting on the floor before a slim early flat-screen LCD television on a low stand, with the same window and courtyard beyond. ACTION: He sits quietly watching the LCD television. CAMERA: Static. VISUAL STYLE: Photorealistic Japanese cinematic realism. Natural colors, realistic shadows and atmospheric depth. Avoid excessive sepia or artificial film damage. HISTORICAL ACCURACY: Early 2000s flat-screen LCD television, 2000s casual clothing, no CRT television, no modern smartphones, no modern vehicles, no modern signage, no objects from later decades. RESTRICTIONS: No readable text. No brand logos. No recognizable copyrighted characters. No exaggerated facial expressions. No unnatural body movement. No sudden object changes. No camera shake. No narration or spoken words."
    },
    {
      "id": 7,
      "year": "2005",
      "slug": "laundry",
      "title": "ベランダ・洗濯物を干す",
      "camera": "Static",
      "prompt": "Create a cinematic, photorealistic video of everyday life in Japan. FORMAT: Vertical 9:16 for YouTube Shorts. Natural cinematic lighting. Realistic Japanese architecture, streets, furniture and everyday objects. Calm, observational camera movement. No narration. No dialogue. No subtitles. No visible text. No logos or watermarks. ERA: 2005. LOCATION: The balcony of the same fictional apartment in Midorigaoka Housing Estate, a five-story 1972-built concrete danchi with 2DK layout, a separate angle facing the balcony laundry line with the neighboring building and the central courtyard visible beyond. SEASON AND TIME: Summer, clear Sunday afternoon, around 4 p.m., warm afternoon sunlight. SUBJECT: A Japanese woman in her thirties in a simple 2000s short-sleeved shirt and casual capri pants, holding folded towels and a wooden laundry clip, with the same balcony and neighboring building. ACTION: She hangs a towel on the balcony laundry line with a wooden clip. CAMERA: Static. VISUAL STYLE: Photorealistic Japanese cinematic realism. Natural colors, realistic shadows and atmospheric depth. Avoid excessive sepia or artificial film damage. HISTORICAL ACCURACY: 2000s casual clothing, wooden laundry clips, old apartment balcony and laundry line, no modern smartphones, no modern vehicles, no modern signage, no objects from later decades. RESTRICTIONS: No readable text. No brand logos. No recognizable copyrighted characters. No exaggerated facial expressions. No unnatural body movement. No sudden object changes. No camera shake. No narration or spoken words."
    },
    {
      "id": 8,
      "year": "2005",
      "slug": "sunset",
      "title": "窓辺・夕焼けの余韻",
      "camera": "Static",
      "prompt": "Create a cinematic, photorealistic video of everyday life in Japan. FORMAT: Vertical 9:16 for YouTube Shorts. Natural cinematic lighting. Realistic Japanese architecture, streets, furniture and everyday objects. Calm, observational camera movement. No narration. No dialogue. No subtitles. No visible text. No logos or watermarks. ERA: 2005. LOCATION: The living room of a fictional apartment in Midorigaoka Housing Estate, a five-story 1972-built concrete danchi with 2DK layout, camera positioned at the living room entrance facing the window and the central courtyard, with the balcony, the neighboring building and the laundry line visible in the same fixed framing across all eras. SEASON AND TIME: Summer, clear Sunday evening, around 6:30 p.m., warm orange sunset light through the window. SUBJECT: The quiet living room with the low wooden table, a folded newspaper, a glass on a coaster and the same window and courtyard beyond, with no one in the frame. ACTION: Sunset light slowly fades across the empty living room floor. CAMERA: Static. VISUAL STYLE: Photorealistic Japanese cinematic realism. Natural colors, realistic shadows and atmospheric depth. Avoid excessive sepia or artificial film damage. HISTORICAL ACCURACY: Simple household objects appropriate to a 2005 Japanese danchi living room, no modern smartphones, no modern vehicles, no modern signage, no objects from later decades. RESTRICTIONS: No readable text. No brand logos. No recognizable copyrighted characters. No exaggerated facial expressions. No unnatural body movement. No sudden object changes. No camera shake. No narration or spoken words."
    }
  ]
}'''

#@title 6) カット定義（制作指示書 第5章のH3プロンプト）
import json
from pathlib import Path

# /content/h3_cuts.json を先にアップロードしていれば、そちらを優先して読みます
CUTS_FILE = Path("/content/h3_cuts.json")
if CUTS_FILE.exists():
    CUTS_DOC = json.loads(CUTS_FILE.read_text(encoding="utf-8"))
    print("読み込み:", CUTS_FILE)
else:
    CUTS_DOC = json.loads(CUTS_JSON)
    CUTS_FILE.write_text(json.dumps(CUTS_DOC, ensure_ascii=False, indent=2), encoding="utf-8")

CUTS = CUTS_DOC["cuts"]
for c in CUTS:
    print("cut%d  %s  %-10s  %d文字" % (c["id"], c["year"], c["slug"], len(c["prompt"])))

# ======================================================================
# ## 5. 生成
# 
# 1本あたり A100 で数分〜十数分が目安（8step / 768x1344 / 5秒）。8カットで 1時間前後を見込みます。
# 
# ### 先頭フレームを固定したい場合（任意）
# `/content/refs/` に **カット番号のファイル名**で画像を置くと、その画像を先頭フレームにした image-to-video になります。
# 
# ```
# /content/refs/cut1.png   ← 1985 居間（窓辺）
# /content/refs/cut2.png
# ...
# ```
# 
# 基準画像フォルダの年代別画像を使う場合は、該当カットの番号にリネームしてコピーしてください（1985→cut1-3、1995→cut4-5、2005→cut6-8）。
# text-to-video でよければ、このフォルダは空のままでOKです。

#@title 7) クリップ生成（カットを順番に実行）
import glob, json, os, shutil, time
import requests
from pathlib import Path

BASE = "http://127.0.0.1:%d" % CFG["port"]
CLIENT = "colab-%d" % int(time.time())
W, H = int(CFG["width"]), int(CFG["height"])

def snap_frames(sec):
    n = max(5, int(round(sec * 24)))
    while n % 17 != 5:
        n += 1
    return n

LENGTH = snap_frames(float(CFG["seconds"]))
print("duration %.2fs -> %d frames (%.2fs)" % (CFG["seconds"], LENGTH, LENGTH / 24.0))

NAMES = {k: Path(v).name for k, v in MODELS.items()}

def build_wf(prompt, seed, cut_id, first_frame=None):
    model_src = ["10", 0] if CFG["use_turbo_lora"] else ["1", 0]
    wf = {
        "1": {"class_type": "UNETLoader", "inputs": {"unet_name": NAMES["unet"], "weight_dtype": "default"}},
        "2": {"class_type": "CLIPLoader", "inputs": {"clip_name": NAMES["clip"], "type": "minimax", "device": "default"}},
        "3": {"class_type": "VAELoader", "inputs": {"vae_name": NAMES["video_vae"]}},
        "4": {"class_type": "VAELoader", "inputs": {"vae_name": NAMES["audio_vae"]}},
        "5": {"class_type": "MiniMaxH3ImageToVideo", "inputs": {
            "clip": ["2", 0], "vae": ["3", 0], "prompt": prompt,
            "width": W, "height": H, "length": LENGTH}},
        "6": {"class_type": "BasicGuider", "inputs": {"model": model_src, "conditioning": ["5", 0]}},
        "7": {"class_type": "KSamplerSelect", "inputs": {"sampler_name": CFG["sampler"]}},
        "8": {"class_type": "BasicScheduler", "inputs": {
            "model": model_src, "scheduler": CFG["scheduler"],
            "steps": int(CFG["steps"]), "denoise": 1.0}},
        "9": {"class_type": "RandomNoise", "inputs": {"noise_seed": int(seed)}},
        "10": {"class_type": "LoraLoaderModelOnly", "inputs": {
            "model": ["1", 0], "lora_name": NAMES["lora"], "strength_model": 1.0}},
        "11": {"class_type": "SamplerCustomAdvanced", "inputs": {
            "noise": ["9", 0], "guider": ["6", 0], "sampler": ["7", 0],
            "sigmas": ["8", 0], "latent_image": ["5", 1]}},
        "12": {"class_type": "VAEDecode", "inputs": {"samples": ["11", 0], "vae": ["3", 0]}},
        "13": {"class_type": "VAEDecodeAudio", "inputs": {"samples": ["11", 0], "vae": ["4", 0]}},
        "14": {"class_type": "CreateVideo", "inputs": {
            "images": ["12", 0], "audio": ["13", 0], "fps": 24, "bit_depth": 8}},
        "15": {"class_type": "SaveVideo", "inputs": {
            "video": ["14", 0], "filename_prefix": "h3/cut%d" % cut_id,
            "format": "auto", "codec": "auto"}},
    }
    if first_frame:
        wf["16"] = {"class_type": "LoadImage", "inputs": {"image": first_frame}}
        wf["5"]["inputs"]["first_frame"] = ["16", 0]
    return wf

def load_ref(cut_id):
    refs = Path(CFG["refs_dir"])
    if not refs.exists():
        return None
    for ext in ("png", "jpg", "jpeg", "webp"):
        p = refs / ("cut%d.%s" % (cut_id, ext))
        if p.exists():
            dst = Path(CFG["comfy_dir"]) / "input" / p.name
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(p, dst)
            print("  参照画像:", p.name)
            return p.name
    return None

def wait_done(pid, timeout=7200):
    t0 = time.time()
    tick = 0
    while time.time() - t0 < timeout:
        hist = requests.get(BASE + "/history/" + pid, timeout=30).json()
        if pid in hist:
            entry = hist[pid]
            st = entry.get("status", {})
            if st.get("status_str") == "error":
                raise RuntimeError(json.dumps(st.get("messages", []), ensure_ascii=False)[:3000])
            return entry
        tick += 1
        if tick % 4 == 0:
            q = requests.get(BASE + "/queue", timeout=20).json()
            print("   ... %4ds running=%d pending=%d" % (
                time.time() - t0, len(q.get("queue_running", [])), len(q.get("queue_pending", []))))
        time.sleep(5)
    raise TimeoutError("timeout: " + pid)

def pick_output(cut_id, since):
    pat = str(Path(CFG["comfy_dir"]) / "output" / "h3" / ("cut%d_*.mp4" % cut_id))
    last = -1
    for _ in range(120):
        files = [f for f in glob.glob(pat) if os.path.getmtime(f) >= since - 5]
        if files:
            f = max(files, key=os.path.getmtime)
            size = os.path.getsize(f)
            if size > 0 and size == last:
                return f
            last = size
        time.sleep(1)
    raise FileNotFoundError(pat)

targets = [c for c in CUTS if not CFG["only_cuts"] or c["id"] in CFG["only_cuts"]]
RAW = Path(CFG["raw_dir"])
RESULTS = []

for cut in targets:
    cid = int(cut["id"])
    seed = int(CFG["seed_base"]) + cid * 997
    print("=" * 64)
    print("cut%d  %s  %s  seed=%d" % (cid, cut["year"], cut["slug"], seed))
    wf = build_wf(cut["prompt"], seed, cid, load_ref(cid))
    since = time.time()
    t0 = time.time()
    r = requests.post(BASE + "/prompt", json={"prompt": wf, "client_id": CLIENT}, timeout=120)
    if r.status_code != 200:
        print("[ERROR] キュー投入に失敗:", r.status_code)
        print(r.text[:3000])
        RESULTS.append({"cut": cid, "error": r.text[:2000]})
        continue
    pid = r.json()["prompt_id"]
    try:
        wait_done(pid)
        src = pick_output(cid, since)
        dst = RAW / ("cut%d_%s_%s.mp4" % (cid, cut["year"], cut["slug"]))
        shutil.copy2(src, dst)
        el = time.time() - t0
        print("[OK] %s  (%.1f 分)" % (dst.name, el / 60.0))
        RESULTS.append({"cut": cid, "year": cut["year"], "slug": cut["slug"],
                        "seed": seed, "file": dst.name, "seconds": round(el, 1)})
    except Exception as e:
        print("[FAIL] cut%d: %s" % (cid, e))
        RESULTS.append({"cut": cid, "error": str(e)[:2000]})

ok = sum(1 for r in RESULTS if "file" in r)
print()
print("生成完了: %d / %d" % (ok, len(targets)))

#@title 8) 後処理（音声除去・1080x1920化）とZIP作成
import json, shutil, subprocess, time
from pathlib import Path

OUT = Path(CFG["out_dir"])
final = []

for r in RESULTS:
    if "file" not in r:
        continue
    src = Path(CFG["raw_dir"]) / r["file"]
    dst = OUT / r["file"]
    if CFG["scale"]:
        tw, th = CFG["scale"].split(":")
        vf = ("-vf scale=%s:%s:force_original_aspect_ratio=increase:flags=lanczos,crop=%s:%s"
              % (tw, th, tw, th))
    else:
        vf = ""
    af = "-an" if CFG["strip_audio"] else "-c:a aac -b:a 192k"
    cmd = ('ffmpeg -y -loglevel error -i "%s" %s %s -c:v libx264 -preset medium -crf %d '
           '-pix_fmt yuv420p -r 24 "%s"') % (src, af, vf, int(CFG["crf"]), dst)
    p = subprocess.run(cmd, shell=True)
    if p.returncode == 0 and dst.exists():
        r["final"] = dst.name
        final.append(dst)
        print("[OK]", dst.name)
    else:
        print("[FAIL]", src.name)

manifest = Path("/content/h3_manifest.json")
manifest.write_text(json.dumps({
    "config": {k: v for k, v in CFG.items() if k not in ("port",)},
    "models": MODELS,
    "length_frames": LENGTH,
    "results": RESULTS,
}, ensure_ascii=False, indent=2), encoding="utf-8")
print("manifest:", manifest)

if final:
    stamp = time.strftime("%Y%m%d_%H%M")
    z = shutil.make_archive("/content/h3_clips_" + stamp, "zip", str(OUT))
    print("ZIP:", z)
    try:
        from google.colab import files
        files.download(z)
    except Exception as e:
        print("ブラウザDLはスキップ:", e)
else:
    print("完成ファイルがありません。前のセルのエラーを確認してください。")

# ======================================================================
# ## 6. 後片付け

#@title 9) ComfyUI サーバを停止（セッション終了前でも可）
import subprocess
subprocess.run("pkill -f 'main.py --listen 127.0.0.1'", shell=True, check=False)
print("stopped")
