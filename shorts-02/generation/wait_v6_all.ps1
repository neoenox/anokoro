$ErrorActionPreference='Stop'
$token=(Get-Content 'E:\FreeVideo\runtime\FreeVideo-engine\agent\token' -Raw).Trim()
$h=@{ Authorization = "Bearer $token" }
$gen='E:\syowa\anokoro\shorts-02\generation'
$jobs=@(
  @{id='j74256aa6b837'; name='v6_cut4'; type='video'},
  @{id='jc9ef91c96ab4'; name='v6_cut6'; type='video'},
  @{id='j0f7c431daee3'; name='bg_evening'; type='image'}
)
foreach($it in $jobs){
  $done=$false
  for($i=0;$i -lt 80;$i++){
    try { $j=Invoke-RestMethod ("http://127.0.0.1:8188/freevideo/agent/v1/jobs/"+$it.id+"?wait=25") -Headers $h -TimeoutSec 35 } catch { Start-Sleep -Seconds 5; continue }
    if($j.status -in @('succeeded','failed','cancelled')){
      Write-Output ($it.name+' STATUS='+$j.status)
      if($j.status -eq 'succeeded'){
        if($it.type -eq 'video'){
          $u=$j.result.video.url; $out=Join-Path $gen ($it.name+'.mp4')
          Invoke-WebRequest ('http://127.0.0.1:8188'+$u) -Headers $h -OutFile $out -TimeoutSec 180
        } else {
          $u=$j.result.url; $out=Join-Path $gen ($it.name+'.jpg')
          Invoke-WebRequest ('http://127.0.0.1:8188'+$u) -Headers $h -OutFile $out -TimeoutSec 120
        }
        Write-Output ('SAVED='+$out)
      }
      $done=$true; break
    }
  }
  if(-not $done){ Write-Output ($it.name+' TIMEOUT') }
}
Write-Output 'V6_ALL_DONE'