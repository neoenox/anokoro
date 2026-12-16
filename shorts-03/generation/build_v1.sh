#!/usr/bin/env bash
# shorts-03 編集: 8カット結合→1080x1920化→オーバーレイ→BGM mux
set -e
FF="/c/Users/neoen/AppData/Local/Programs/Streamlink/ffmpeg/ffmpeg.exe"
GEN="E:/syowa/anokoro/shorts-03/generation"
SEG="$GEN/segments_v1"; OV="$GEN/overlays"
mkdir -p "$SEG"

# カット別ソース（cut5はr4採用）
declare -A SRC=(
 [1]="$GEN/segments/cut1.mp4" [2]="$GEN/segments/cut2.mp4" [3]="$GEN/segments/cut3.mp4"
 [4]="$GEN/segments/cut4.mp4" [5]="$GEN/segments/cut5_r4.mp4" [6]="$GEN/segments/cut6.mp4"
 [7]="$GEN/segments/cut7.mp4" [8]="$GEN/segments/cut8.mp4"
)
DUR=( [1]=2.0 [2]=5.0 [3]=5.0 [4]=5.0 [5]=5.0 [6]=5.0 [7]=5.0 [8]=6.0 )

segs=()
for c in 1 2 3 4 5 6 7 8; do
  out="$SEG/cut$c.mp4"
  vf="scale=1080:1920:flags=lanczos,fps=30"
  [ "$c" = "8" ] && vf="$vf,tpad=stop_mode=clone:stop_duration=2"
  "$FF" -hide_banner -y -i "${SRC[$c]}" -vf "$vf" -t "${DUR[$c]}" -an \
    -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p "$out"
  segs+=("$out")
done

list="$SEG/list.txt"; : > "$list"
for s in "${segs[@]}"; do echo "file '$(cygpath -w "$s" | sed "s/\\\\/\\//g")'" >> "$list"; done
# concatはWindowsパスで
: > "$list"
for s in "${segs[@]}"; do p=$(echo "$s" | sed 's|/|\\|g'); echo "file '$p'" >> "$list"; done
"$FF" -hide_banner -y -f concat -safe 0 -i "$list" -c copy "$SEG/base.mp4"

# オーバーレイ: opening(0-2s) / era1985(2-12) / era1995(12-22) / era2005(22-32) / note(32-37)
fc="[1:v]format=rgba,fade=t=in:st=0:d=0.3:alpha=1,fade=t=out:st=1.6:d=0.4:alpha=1[o1];"
fc+="[2:v]format=rgba,fade=t=in:st=2:d=0.4:alpha=1,fade=t=out:st=11.4:d=0.6:alpha=1[o2];"
fc+="[3:v]format=rgba,fade=t=in:st=12:d=0.4:alpha=1,fade=t=out:st=21.4:d=0.6:alpha=1[o3];"
fc+="[4:v]format=rgba,fade=t=in:st=22:d=0.4:alpha=1,fade=t=out:st=31.4:d=0.6:alpha=1[o4];"
fc+="[5:v]format=rgba,fade=t=in:st=32:d=0.4:alpha=1,fade=t=out:st=36.4:d=0.6:alpha=1[o5];"
fc+="[0:v][o1]overlay=x=0:y=0:enable='between(t,0,2)'[v1];"
fc+="[v1][o2]overlay=x=0:y=0:enable='between(t,2,12)'[v2];"
fc+="[v2][o3]overlay=x=0:y=0:enable='between(t,12,22)'[v3];"
fc+="[v3][o4]overlay=x=0:y=0:enable='between(t,22,32)'[v4];"
fc+="[v4][o5]overlay=x=0:y=0:enable='between(t,32,37)'[v5]"

"$FF" -hide_banner -y \
  -i "$SEG/base.mp4" \
  -loop 1 -framerate 30 -i "$OV/opening.png" \
  -loop 1 -framerate 30 -i "$OV/era1985.png" \
  -loop 1 -framerate 30 -i "$OV/era1995.png" \
  -loop 1 -framerate 30 -i "$OV/era2005.png" \
  -loop 1 -framerate 30 -i "$OV/note.png" \
  -filter_complex "$fc" -map "[v5]" -t 38 \
  -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p \
  "$SEG/video_noaudio.mp4"

# BGM mux（shorts-02と同一音源・同一トリム済み 38s）
"$FF" -hide_banner -y -i "$SEG/video_noaudio.mp4" \
  -i "E:/syowa/anokoro/shorts-02/generation/audio_bgm_v7.wav" \
  -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart \
  "E:/syowa/anokoro/shorts-03/放課後、家に帰るまで_完成版_v1.mp4"
echo "DONE"
