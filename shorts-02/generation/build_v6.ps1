$ErrorActionPreference='Stop'
$gen='E:\syowa\anokoro\shorts-02\generation'
$segDir=Join-Path $gen 'segments_v6'; New-Item -ItemType Directory -Force -Path $segDir | Out-Null
$durations=@{1=2.0;2=5.0;3=5.0;4=5.0;5=5.0;6=5.0;7=5.0;8=6.0}
$srcs=@{
 1=(Join-Path $gen 'segments_v3b\cut1.mp4')
 2=(Join-Path $gen 'v7_cut2.mp4')
 3=(Join-Path $gen 'segments_v3b\cut3.mp4')
 4=(Join-Path $gen 'v6_cut4.mp4')
 5=(Join-Path $gen 'segments_v3b\cut5.mp4')
 6=(Join-Path $gen 'v6_cut6.mp4')
 7=(Join-Path $gen 'segments_v3b\cut7.mp4')
 8=(Join-Path $gen 'v7_cut8.mp4')
}
$segs=@()
for($cut=1;$cut -le 8;$cut++){
  if($cut -in @(1,3,5,7)){ $segs+=$srcs[$cut] }
  else {
    $seg=Join-Path $segDir ("cut{0}.mp4" -f $cut)
    $vf='scale=1080:1920:flags=lanczos,fps=30'
    if($cut -eq 8){$vf+=',tpad=stop_mode=clone:stop_duration=2'}
    & ffmpeg -hide_banner -y -i $srcs[$cut] -vf $vf -t $durations[$cut] -an -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p $seg
    if($LASTEXITCODE -ne 0){throw "segment $cut failed"}
    $segs+=$seg
  }
}
$list=Join-Path $segDir 'list.txt'; $lines=@(); foreach($s in $segs){$lines+=("file '"+($s -replace '\\','/')+"'")}
Set-Content -Path $list -Value $lines -Encoding ASCII
$base=Join-Path $gen 'base_v6.mp4'
& ffmpeg -hide_banner -y -f concat -safe 0 -i $list -c copy $base
$ov=Join-Path $gen 'overlays_s1_v3'; $no=Join-Path $gen 'video_noaudio_v6.mp4'
$f=@(
 "[1:v]format=rgba,fade=t=in:st=2:d=0.4:alpha=1,fade=t=out:st=5.4:d=0.6:alpha=1[o1]",
 "[2:v]format=rgba,fade=t=in:st=12:d=0.4:alpha=1,fade=t=out:st=15.4:d=0.6:alpha=1[o2]",
 "[3:v]format=rgba,fade=t=in:st=22:d=0.4:alpha=1,fade=t=out:st=25.4:d=0.6:alpha=1[o3]",
 "[0:v][o1]overlay=x=0:y='if(lt(t,2.4),160-80*(t-2)/0.4,80)':enable='between(t,2,6)'[v1]",
 "[v1][o2]overlay=x=0:y='if(lt(t,12.4),160-80*(t-12)/0.4,80)':enable='between(t,12,16)'[v2]",
 "[v2][o3]overlay=x=0:y='if(lt(t,22.4),160-80*(t-22)/0.4,80)':enable='between(t,22,26)'[v3]"
) -join ';'
& ffmpeg -hide_banner -y -i $base -loop 1 -framerate 30 -i (Join-Path $ov 'era1985.png') -loop 1 -framerate 30 -i (Join-Path $ov 'era1995.png') -loop 1 -framerate 30 -i (Join-Path $ov 'era2005.png') -filter_complex $f -map '[v3]' -t 38 -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p $no
$final='E:\syowa\anokoro\shorts-02\商店街へ買い物に行く午後_完成版_v6.mp4'
& ffmpeg -hide_banner -y -i $no -i (Join-Path $gen 'audio_bgm_v7.wav') -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart $final
Write-Output "DONE $final"