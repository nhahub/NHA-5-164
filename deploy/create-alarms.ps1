param(
    [Parameter(Mandatory=$true)][string]$InstanceId,
    [string]$Region = "us-east-1",
    [string]$Profile = "churn-deploy"
)

aws cloudwatch put-metric-alarm `
    --alarm-name "Customer-Churn-High-CPU" `
    --alarm-description "Alert when EC2 CPU utilization exceeds 80 percent for two consecutive periods" `
    --namespace AWS/EC2 --metric-name CPUUtilization `
    --dimensions "Name=InstanceId,Value=$InstanceId" `
    --statistic Average --period 300 --evaluation-periods 2 `
    --datapoints-to-alarm 2 --threshold 80 `
    --comparison-operator GreaterThanThreshold `
    --treat-missing-data notBreaching --region $Region --profile $Profile
if ($LASTEXITCODE -ne 0) { throw "CPU alarm creation failed." }

aws cloudwatch put-metric-alarm `
    --alarm-name "Customer-Churn-API-ServerErrors" `
    --alarm-description "Alert when Customer Churn API records HTTP 5xx errors" `
    --namespace "CustomerChurn/API" --metric-name ServerErrors `
    --statistic Sum --period 60 --evaluation-periods 1 `
    --datapoints-to-alarm 1 --threshold 0 `
    --comparison-operator GreaterThanThreshold `
    --treat-missing-data notBreaching --region $Region --profile $Profile
if ($LASTEXITCODE -ne 0) { throw "Server errors alarm creation failed." }

Write-Host "CloudWatch alarms configured."
