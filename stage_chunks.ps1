
$bsk = 'C:/Users/neoen/.local/bin/bsk.exe'
$scope = 'shorts01-review-20261202'
$b64 = Get-Content -Raw -Path 'E:/syowa/anokoro/shorts-01/review_upload.b64'
$chunkSize = 16000
$chunks = [Math]::Ceiling($b64.Length / $chunkSize)
Write-Output "total chunks: $chunks"
for ($i=0; $i -lt $chunks; $i++) {
    $start = $i * $chunkSize
    $len = [Math]::Min($chunkSize, $b64.Length - $start)
    $chunk = $b64.Substring($start, $len)
    $js = "window.reviewChunks=window.reviewChunks||[];window.reviewChunks.push('$chunk');"
    $out = & $bsk evaluate --scope $scope --unverified --json $js 2>&1
    if ($LASTEXITCODE -ne 0) { Write-Output "FAILED chunk $i : $out"; break }
    if ($i % 5 -eq 0) { Write-Output "staged $i / $chunks" }
}
Write-Output "done"
