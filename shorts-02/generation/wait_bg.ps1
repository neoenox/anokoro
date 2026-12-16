$ErrorActionPreference='Stop'
$token=(Get-Content 'E:\FreeVideo\runtime\FreeVideo-engine\agent\token' -Raw).Trim()
$h=@{ Authorization = "Bearer $token" }
$id='je568d8f6db69'
$out='E:\syowa\anokoro\shorts-02\generation\bg_job.json'
for($i=0;$i -lt 120;$i++){
  try { $j=Invoke-RestMethod ("http://127.0.0.1:8188/freevideo/agent/v1/jobs/$id?wait=25") -Headers $h -TimeoutSec 35 } catch { Start-Sleep -Seconds 5; continue }
  $job=$j.job
  if($job.status -in @('succeeded','failed','cancelled')){
    $j | ConvertTo-Json -Depth 12 | Set-Content $out -Encoding UTF8
    Write-Output ("STATUS="+$job.status)
    if($job.status -eq 'succeeded'){ Write-Output ("RESULT="+($job.result | ConvertTo-Json -Depth 8 -Compress)) }
    break
  }
  Write-Output ("status="+$job.status+" waiting_for="+($job.waiting_for -join ','))
}
Write-Output 'BG_WAIT_DONE'