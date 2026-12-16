$ErrorActionPreference = 'Stop'
$gen = 'E:\syowa\anokoro\shorts-02\generation'
$base = Join-Path $gen 'base_v3b.mp4'
$ov = Join-Path $gen 'overlays_s1'
$no = Join-Path $gen 'video_noaudio_v3c.mp4'
$f = @(
  "[1:v]format=rgba,fade=t=in:st=2:d=0.4:alpha=1,fade=t=out:st=5.4:d=0.6:alpha=1[o1]",
  "[2:v]format=rgba,fade=t=in:st=12:d=0.4:alpha=1,fade=t=out:st=15.4:d=0.6:alpha=1[o2]",
  "[3:v]format=rgba,fade=t=in:st=22:d=0.4:alpha=1,fade=t=out:st=25.4:d=0.6:alpha=1[o3]",
  "[0:v][o1]overlay=x=0:y='if(lt(t,2.4),160-80*(t-2)/0.4,80)':enable='between(t,2,6)'[v1]",
  "[v1][o2]overlay=x=0:y='if(lt(t,12.4),160-80*(t-12)/0.4,80)':enable='between(t,12,16)'[v2]",
  "[v2][o3]overlay=x=0:y='if(lt(t,22.4),160-80*(t-22)/0.4,80)':enable='between(t,22,26)'[v3]"
) -join ';'
& ffmpeg -hide_banner -y -i $base -loop 1 -framerate 30 -i (Join-Path $ov 'era1985.png') -loop 1 -framerate 30 -i (Join-Path $ov 'era1995.png') -loop 1 -framerate 30 -i (Join-Path $ov 'era2005.png') -filter_complex $f -map '[v3]' -t 38 -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p $no
if ($LASTEXITCODE -ne 0) { throw 'overlay failed' }
$final = 'E:\syowa\anokoro\shorts-02\商店街へ買い物に行く午後_完成版_v3c.mp4'
& ffmpeg -hide_banner -y -i $no -i (Join-Path $gen 'audio_bed.wav') -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart $final
if ($LASTEXITCODE -ne 0) { throw 'mux failed' }
Write-Output "DONE $final"