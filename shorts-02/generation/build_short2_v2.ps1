$ErrorActionPreference = 'Stop'
$root = 'E:\syowa\anokoro\shorts-02\generation'
$outRoot = 'E:\FreeVideo\runtime\ComfyUI\output'
$segDir = Join-Path $root 'segments'
New-Item -ItemType Directory -Force -Path $segDir | Out-Null
$status = Get-Content (Join-Path $root 'status_v2.json') -Raw | ConvertFrom-Json

function Find-Mp4File($obj) {
  if ($null -eq $obj) { return $null }
  if ($obj -is [System.Management.Automation.PSCustomObject]) {
    $names = $obj.PSObject.Properties.Name
    if (($names -contains 'filename') -and ($obj.filename -match '\.mp4$')) { return $obj }
    foreach ($n in $names) { $r = Find-Mp4File $obj.$n; if ($r) { return $r } }
  } elseif ($obj -is [System.Array]) {
    foreach ($i in $obj) { $r = Find-Mp4File $i; if ($r) { return $r } }
  }
  return $null
}

$durations = @{1=2.0;2=5.0;3=5.0;4=5.0;5=5.0;6=5.0;7=5.0;8=6.0}
$segments = @()
for ($cut=1; $cut -le 8; $cut++) {
  $entry = $status."$cut"
  if (-not $entry -or -not $entry.done) { throw "cut $cut is not ready" }
  $f = Find-Mp4File $entry.outputs
  if (-not $f) { throw "cut $cut has no mp4 output" }
  $src = if ($f.subfolder) { Join-Path (Join-Path $outRoot $f.subfolder) $f.filename } else { Join-Path $outRoot $f.filename }
  if (-not (Test-Path $src)) { throw "missing source $src" }
  $seg = Join-Path $segDir ("cut{0}.mp4" -f $cut)
  $dur = $durations[$cut]
  $vf = 'scale=1080:1920:flags=lanczos,fps=30'
  if ($cut -eq 8) { $vf += ',tpad=stop_mode=clone:stop_duration=2' }
  & ffmpeg -hide_banner -y -i $src -vf $vf -t $dur -an -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p $seg
  if ($LASTEXITCODE -ne 0) { throw "ffmpeg failed on cut $cut" }
  $segments += $seg
}

$list = Join-Path $segDir 'list.txt'
$lines = foreach ($s in $segments) { "file '$($s -replace '\\','/')'" }
Set-Content -Path $list -Value $lines -Encoding ASCII
$base = Join-Path $root 'base.mp4'
& ffmpeg -hide_banner -y -f concat -safe 0 -i $list -c copy $base
if ($LASTEXITCODE -ne 0) { throw 'concat failed' }

$ov = Join-Path $root 'overlays'
$noaudio = Join-Path $root 'video_noaudio.mp4'
$filter = @(
  "[0:v][1:v]overlay=0:0:enable='between(t,0,2)'[v1]",
  "[v1][2:v]overlay=0:0:enable='between(t,2,12)'[v2]",
  "[v2][3:v]overlay=0:0:enable='between(t,12,22)'[v3]",
  "[v3][4:v]overlay=0:0:enable='between(t,22,32)'[v4]",
  "[v4][5:v]overlay=0:0:enable='between(t,32,38)'[v5]"
) -join ';'
& ffmpeg -hide_banner -y -i $base `
  -i (Join-Path $ov 'opening.png') -i (Join-Path $ov 'era1985.png') -i (Join-Path $ov 'era1995.png') -i (Join-Path $ov 'era2005.png') -i (Join-Path $ov 'note.png') `
  -filter_complex $filter -map '[v5]' -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p $noaudio
if ($LASTEXITCODE -ne 0) { throw 'overlay failed' }

$final = 'E:\syowa\anokoro\shorts-02\商店街へ買い物に行く午後_完成版_v2.mp4'
& ffmpeg -hide_banner -y -i $noaudio -i (Join-Path $root 'audio_bed.wav') -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart $final
if ($LASTEXITCODE -ne 0) { throw 'mux failed' }
Write-Output "DONE $final"