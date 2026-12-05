param(
    [Parameter(Mandatory=$true)][string]$InstanceId,
    [string]$DashboardName = "Customer-Churn-Monitoring",
    [string]$Region = "us-east-1",
    [string]$Profile = "churn-deploy"
)

$TemplatePath = Join-Path $PSScriptRoot "cloudwatch\dashboard.template.json"
$Body = Get-Content -Raw -Path $TemplatePath
$Body = $Body.Replace("__EC2_INSTANCE_ID__", $InstanceId)
$TempBody = Join-Path $env:TEMP "customer-churn-dashboard.generated.json"
[System.IO.File]::WriteAllText($TempBody, $Body, (New-Object System.Text.UTF8Encoding($false)))

aws cloudwatch put-dashboard `
    --dashboard-name $DashboardName `
    --dashboard-body "file://$TempBody" `
    --region $Region `
    --profile $Profile

if ($LASTEXITCODE -ne 0) { throw "CloudWatch dashboard deployment failed." }
Write-Host "Dashboard published: $DashboardName"
