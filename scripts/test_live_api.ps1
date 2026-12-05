param(
    [Parameter(Mandatory=$true)][string]$BaseUrl
)

$ProjectRoot = Split-Path -Parent $PSScriptRoot
$RequestPath = Join-Path $ProjectRoot "models\example_request.json"
$Body = Get-Content -Raw -Path $RequestPath

Write-Host "Checking API health..."
Invoke-RestMethod -Uri "$BaseUrl/health" -Method Get | ConvertTo-Json -Depth 5

Write-Host "Submitting example prediction..."
$response = Invoke-RestMethod -Uri "$BaseUrl/predict" -Method Post `
    -ContentType "application/json" -Body $Body
$response | ConvertTo-Json -Depth 5
