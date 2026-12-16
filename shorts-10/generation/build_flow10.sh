#!/usr/bin/env bash
# shorts-10「大晦日の茶の間とテレビ」 Flow 6カット → 27秒
#   flow10_v1_subs.mp4   : 字幕あり（出荷想定）
#   flow10_v1_nosubs.mp4 : 字幕なし（比較用）
# 使い方: bash build_flow10.sh [subs|nosubs|all]
set -euo pipefail

FF="/c/Users/neoen/AppData/Local/Programs/Streamlink/ffmpeg/ffmpeg.exe"
G="E:/syowa/anokoro/shorts-10/generation"
SEG="$G/segments"
OV="$G/overlays"
BGM="E:/syowa/anokoro/shorts-02/generation/audio_bgm_v7.wav"

UP="fps=30,scale=1080:1920:flags=lanczos,unsharp=3:3:0.4:3:3:0,setsar=1,noise=alls=3:allf=t,format=yuv420p"

build() { # out subs(0/1)
  local out="$1" subs="$2"
  local -a in=(-i "$SEG/c1.mp4" -i "$SEG/c2.mp4" -i "$SEG/c3.mp4" \
               -i "$SEG/c4.mp4" -i "$SEG/c5.mp4" -i "$SEG/c6.mp4" -i "$BGM")
  local fc=""
  fc+="[0:v]trim=start=1.0:duration=2,setpts=PTS-STARTPTS,${UP}[c0];"
  fc+="[1:v]trim=start=0.5:duration=5,setpts=PTS-STARTPTS,${UP}[c1];"
  fc+="[2:v]trim=start=0.5:duration=5,setpts=PTS-STARTPTS,${UP}[c2];"
  fc+="[3:v]trim=start=0.5:duration=5,setpts=PTS-STARTPTS,${UP}[c3];"
  fc+="[4:v]trim=start=0.5:duration=5,setpts=PTS-STARTPTS,${UP}[c4];"
  fc+="[5:v]trim=start=0.5:duration=5,setpts=PTS-STARTPTS,${UP}[c5];"
  fc+="[c0][c1][c2][c3][c4][c5]concat=n=6:v=1:a=0[base];"
  fc+="[6:a]atrim=0:27,asetpts=N/SR/TB,afade=t=out:st=26:d=1[a];"
  local last="[base]"

  if [ "$subs" = "1" ]; then
    # 1985=0-7 / 1995=7-12 / 2005=12-22 / エンド=23-27
    in+=(-loop 1 -framerate 30 -i "$OV/era1985.png" \
         -loop 1 -framerate 30 -i "$OV/era1995.png" \
         -loop 1 -framerate 30 -i "$OV/era2005.png" \
         -loop 1 -framerate 30 -i "$OV/ending.png")
    fc+="[7:v]format=rgba,fade=t=in:st=0:d=0.25:alpha=1,fade=t=out:st=6.8:d=0.2:alpha=1[s1];"
    fc+="[8:v]format=rgba,fade=t=in:st=7:d=0.25:alpha=1,fade=t=out:st=11.8:d=0.2:alpha=1[s2];"
    fc+="[9:v]format=rgba,fade=t=in:st=12:d=0.25:alpha=1,fade=t=out:st=21.8:d=0.2:alpha=1[s3];"
    fc+="[10:v]format=rgba,fade=t=in:st=23:d=0.6:alpha=1,fade=t=out:st=26.4:d=0.6:alpha=1[s4];"
    fc+="[base][s1]overlay=0:0:enable='between(t,0,7)'[o1];"
    fc+="[o1][s2]overlay=0:0:enable='between(t,7,12)'[o2];"
    fc+="[o2][s3]overlay=0:0:enable='between(t,12,22)'[o3];"
    fc+="[o3][s4]overlay=0:0:enable='between(t,23,27)'[o4];"
    last="[o4]"
  fi

  "$FF" -hide_banner -y -loglevel error "${in[@]}" -filter_complex "$fc" \
    -map "$last" -map "[a]" \
    -c:v libx264 -crf 21 -preset medium -pix_fmt yuv420p -r 30 \
    -c:a aac -b:a 192k -shortest -movflags +faststart \
    "$out"
  echo "--- $out"
  "$FF" -hide_banner -i "$out" 2>&1 | grep -E 'Duration|Stream #0:0' || true
}

case "${1:-all}" in
  subs)   build "$G/flow10_v1_subs.mp4" 1 ;;
  v2)     build "$G/flow10_v2_subs.mp4" 1 ;;
  v3)     build "$G/flow10_v3_subs.mp4" 1 ;;
  nosubs) build "$G/flow10_v1_nosubs.mp4" 0 ;;
  all)
    build "$G/flow10_v1_subs.mp4" 1
    build "$G/flow10_v1_nosubs.mp4" 0
    ;;
esac
