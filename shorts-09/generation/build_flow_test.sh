#!/usr/bin/env bash
# Flow 6本 → 27秒テスト編集（字幕あり/なし）
#   flow_test_v2.mp4        : 字幕なし・出荷想定画質（lanczos+軽シャープ+グレイン / crf21）
#   flow_test_v3_subs.mp4   : 字幕あり・同上
#   flow_test_v1_clean.mp4  : 字幕なし・補正なし比較用（crf20）
set -euo pipefail

FF="/c/Users/neoen/AppData/Local/Programs/Streamlink/ffmpeg/ffmpeg.exe"
D="/c/Users/neoen/Dropbox/PC/Downloads"
G="E:/syowa/anokoro/shorts-09/generation"
OV="$G/overlays"
BGM="E:/syowa/anokoro/shorts-02/generation/audio_bgm_v7.wav"

C1="$D/Sunlight_entering_empty_classroom_9370ab16.mp4"
C2="$D/School_lunch_tray_on_desk_31925c96.mp4"
C3="$D/Steam_rising_from_school_lunch_3ce143ef.mp4"
C4="$D/Steam_rising_from_school_lunch_c4978433.mp4"
C5="$D/Light_moves_across_blank_whiteboard_a4d67b8b.mp4"
C6="$D/Empty_classroom_fading_to_dusk_611e58f9.mp4"

UP_CLEAN="fps=30,scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p"
UP_SHIP="fps=30,scale=1080:1920:flags=lanczos,unsharp=3:3:0.4:3:3:0,setsar=1,noise=alls=3:allf=t,format=yuv420p"

build() { # out up crf subs(0/1)
  local out="$1" up="$2" crf="$3" subs="$4"
  local -a in=(-i "$C1" -i "$C2" -i "$C3" -i "$C4" -i "$C5" -i "$C6" -i "$BGM")
  local fc=""
  fc+="[0:v]trim=start=1.0:duration=2,setpts=PTS-STARTPTS,${up}[c0];"
  fc+="[1:v]trim=start=0.5:duration=5,setpts=PTS-STARTPTS,${up}[c1];"
  fc+="[2:v]trim=start=0.5:duration=5,setpts=PTS-STARTPTS,${up}[c2];"
  fc+="[3:v]trim=start=0.5:duration=5,setpts=PTS-STARTPTS,${up}[c3];"
  fc+="[4:v]trim=start=0.5:duration=5,setpts=PTS-STARTPTS,${up}[c4];"
  fc+="[5:v]trim=start=0.5:duration=5,setpts=PTS-STARTPTS,${up}[c5];"
  fc+="[c0][c1][c2][c3][c4][c5]concat=n=6:v=1:a=0[base];"
  fc+="[6:a]atrim=0:27,asetpts=N/SR/TB,afade=t=out:st=26:d=1[a];"
  local last="[base]"

  if [ "$subs" = "1" ]; then
    # ブロック: 1985=0-7 / 1995=7-12 / 2005=12-22 / エンド=23-27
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
    -c:v libx264 -crf "$crf" -preset medium -pix_fmt yuv420p -r 30 \
    -c:a aac -b:a 192k -shortest -movflags +faststart \
    "$out"
  echo "--- $out"
  "$FF" -hide_banner -i "$out" 2>&1 | grep -E 'Duration|Stream #0:0' || true
}

# 使い方: bash build_flow_test.sh [all|reviewed]
#   all      = 字幕なし2本（v2 / v1_clean）
#   reviewed = レビュー反映版（v4_reviewed）
# ※ v3_subs は初回ビルドのまま保存（旧オーバーレイで作った記録）
case "${1:-all}" in
  reviewed) build "$G/flow_test_v4_reviewed.mp4" "$UP_SHIP" 21 1 ;;
  all)
    build "$G/flow_test_v2.mp4"       "$UP_SHIP"  21 0
    build "$G/flow_test_v1_clean.mp4" "$UP_CLEAN" 20 0
    ;;
esac
