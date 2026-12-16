$ErrorActionPreference = 'Stop'
$gen = 'E:\syowa\anokoro\shorts-02\generation'
$outRoot = 'E:\FreeVideo\runtime\ComfyUI\output'
$st = Get-Content (Join-Path $gen 'status_v2.json') -Raw | ConvertFrom-Json
function Src($cut){
  $f = $st."$cut".outputs.'1'.images[0]
  return (Join-Path (Join-Path $outRoot $f.subfolder) $f.filename)
}
$segDir = Join-Path $gen 'segments_v2_clean'
New-Item -ItemType Directory -Force -Path $segDir | Out-Null
$durations = @{1=2.0;2=5.0;3=5.0;4=5.0;5=5.0;6=5.0;7=5.0;8=6.0}
$segs = @()
for ($cut=1; $cut -le 8; $cut++) {
  $seg = Join-Path $segDir ("cut{0}.mp4" -f $cut)
  $vf = 'scale=1080:1920:flags=lanczos,fps=30'
  if ($cut -eq 8) { $vf += ',tpad=stop_mode=clone:stop_duration=2' }
  & ffmpeg -hide_banner -y -i (Src $cut) -vf $vf -t $durations[$cut] -an -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p $seg
  if ($LASTEXITCODE -ne 0) { throw "segment $cut failed" }
  $segs += $seg
}
$list = Join-Path $segDir 'list.txt'
$lines = @()
foreach ($s in $segs) { $lines += ("file '" + ($s -replace '\\','/') + "'") }
Set-Content -Path $list -Value $lines -Encoding ASCII
$base = Join-Path $gen 'base_v2_clean.mp4'
& ffmpeg -hide_banner -y -f concat -safe 0 -i $list -c copy $base
if ($LASTEXITCODE -ne 0) { throw 'concat failed' }
$ov = Join-Path $gen 'overlays_clean'
$no = Join-Path $gen 'video_noaudio_v2_clean.mp4'
$filter = @(
  "[0:v][1:v]overlay=0:0:enable='between(t,0,2)'[v1]",
  "[v1][2:v]overlay=0:0:enable='between(t,2,12)'[v2]",
  "[v2][3:v]overlay=0:0:enable='between(t,12,22)'[v3]",
  "[v3][4:v]overlay=0:0:enable='between(t,22,32)'[v4]"
) -join ';'
& ffmpeg -hide_banner -y -i $base -i (Join-Path $ov 'opening.png') -i (Join-Path $ov 'year1985.png') -i (Join-Path $ov 'year1995.png') -i (Join-Path $ov 'year2005.png') -filter_complex $filter -map '[v4]' -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p $no
if ($LASTEXITCODE -ne 0) { throw 'overlay failed' }
$final = 'E:\syowa\anokoro\shorts-02\商店街へ買い物に行く午後_完成版_v2_clean.mp4'
& ffmpeg -hide_banner -y -i $no -i (Join-Path $gen 'audio_bed.wav') -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart $final
if ($LASTEXITCODE -ne 0) { throw 'mux failed' }
Write-Output "DONE $final"