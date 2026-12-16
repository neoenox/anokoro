$ErrorActionPreference='Stop'
$token=(Get-Content 'E:\FreeVideo\runtime\FreeVideo-engine\agent\token' -Raw).Trim()
$h=@{ Authorization = "Bearer $token" }
$gen='E:\syowa\anokoro\shorts-02\generation'
$jobs=@(@{id='j7d6b9d5aa195';name='v7_cut2'},@{id='jd7413c42d3c7';name='v7_cut8'})
foreach($it in $jobs){
  for($i=0;$i -lt 80;$i++){
    try{$j=Invoke-RestMethod ("http://127.0.0.1:8188/freevideo/agent/v1/jobs/"+$it.id+"?wait=25") -Headers $h -TimeoutSec 35}catch{Start-Sleep -Seconds 5;continue}
    if($j.status -in @('succeeded','failed','cancelled')){
      Write-Output ($it.name+' STATUS='+$j.status)
      if($j.status -eq 'succeeded'){
        $u=$j.result.video.url; $out=Join-Path $gen ($it.name+'.mp4')
        Invoke-WebRequest ('http://127.0.0.1:8188'+$u) -Headers $h -OutFile $out -TimeoutSec 180
        Write-Output ('SAVED='+$out)
      }
      break
    }
  }
}
Write-Output 'V7_DONE'