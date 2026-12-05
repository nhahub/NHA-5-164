#!/bin/bash
set -Eeuo pipefail

# Replace __AWS_ACCOUNT_ID__ before using this template.
REGION="us-east-1"
AWS_ACCOUNT_ID="__AWS_ACCOUNT_ID__"
REGISTRY="${AWS_ACCOUNT_ID}.dkr.ecr.${REGION}.amazonaws.com"
IMAGE="${REGISTRY}/customer-churn-api:1.0"
LOG_GROUP="/customer-churn/api"
LOG_STREAM="ec2-customer-churn-api"

# Install and start Docker.
dnf install -y docker
systemctl enable --now docker

# Ensure the Systems Manager agent is running (present on standard AL2023 AMIs).
systemctl enable --now amazon-ssm-agent

# Authenticate to ECR using the attached EC2 instance role; no static keys.
LOGIN_OK=0
for attempt in $(seq 1 12); do
    if aws ecr get-login-password --region "$REGION" \
        | docker login --username AWS --password-stdin "$REGISTRY"; then
        LOGIN_OK=1
        break
    fi
    echo "ECR login attempt ${attempt} failed; retrying in 10 seconds."
    sleep 10
done

if [ "$LOGIN_OK" -ne 1 ]; then
    echo "ECR authentication failed" >&2
    exit 1
fi

docker pull "$IMAGE"

docker run -d \
    --name customer-churn-api \
    --restart unless-stopped \
    --log-driver=awslogs \
    --log-opt "awslogs-region=${REGION}" \
    --log-opt "awslogs-group=${LOG_GROUP}" \
    --log-opt "awslogs-stream=${LOG_STREAM}" \
    --log-opt awslogs-create-group=false \
    -p 127.0.0.1:8000:8000 \
    "$IMAGE"

echo "Customer Churn API deployment completed."
