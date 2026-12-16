$ErrorActionPreference='Stop'
$token=(Get-Content 'E:\FreeVideo\runtime\FreeVideo-engine\agent\token' -Raw).Trim()
$h=@{ Authorization = "Bearer $token" }
$id='j09a377c47270'
$json='E:\syowa\anokoro\shorts-02\generation\v6_cut2_job.json'
for($i=0;$i -lt 80;$i++){
  try { $j=Invoke-RestMethod ("http://127.0.0.1:8188/freevideo/agent/v1/jobs/$id?wait=25") -Headers $h -TimeoutSec 35 } catch { Start-Sleep -Seconds 5; continue }
  if($j.status -in @('succeeded','failed','cancelled')){
    $j | ConvertTo-Json -Depth 12 | Set-Content $json -Encoding UTF8
    Write-Output ('STATUS='+$j.status)
    if($j.status -eq 'succeeded'){
      $u=$j.result.video.url
      $out='E:\syowa\anokoro\shorts-02\generation\v6_cut2.mp4'
      Invoke-WebRequest ('http://127.0.0.1:8188'+$u) -Headers $h -OutFile $out -TimeoutSec 120
      Write-Output ('SAVED='+$out)
    }
    break
  }
  Write-Output ('status='+$j.status)
}
Write-Output 'V6_CUT2_DONE'