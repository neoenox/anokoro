$ErrorActionPreference = 'Stop'
$statusPath = 'E:\syowa\anokoro\shorts-02\generation\status_v2.json'
$log = 'E:\syowa\anokoro\shorts-02\generation\finalize_v2.log'
function Log($m) { Add-Content -Path $log -Value ((Get-Date -Format o) + ' ' + $m) }
Log 'v2 waiting for generation'
while ($true) {
  if (Test-Path $statusPath) {
    try { $st = Get-Content $statusPath -Raw | ConvertFrom-Json } catch { $st = $null }
    if ($st) {
      $done = 0; $err = 0
      foreach ($p in $st.PSObject.Properties) { if ($p.Value.done) { $done++ }; if ($p.Value.error) { $err++ } }
      if ($err -gt 0) { throw "generation error: $err cut(s)" }
      if ($done -eq 8) { break }
    }
  }
  Start-Sleep -Seconds 30
}
Log 'v2 generation complete, building'
& 'E:\syowa\anokoro\shorts-02\generation\build_short2_v2.ps1' *>> $log
if ($LASTEXITCODE -ne 0) { throw 'build failed' }
$final = 'E:\syowa\anokoro\shorts-02\商店街へ買い物に行く午後_完成版_v2.mp4'
$probe = & ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_name,width,height,r_frame_rate -of json $final 2>&1
Log ($probe | Out-String)
Log 'ALL DONE V2'
Write-Output 'ALL DONE V2'