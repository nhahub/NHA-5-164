# Deployment and Execution Guide

## 1. Deployed environment

| Item | Recorded value |
|---|---|
| Cloud provider | AWS |
| Region | `us-east-1` |
| Compute | EC2 `t3.small` |
| Container registry | ECR repository `customer-churn-api` |
| Image tag | `1.0` (recorded release tag) |
| Container | `customer-churn-api` |
| Public hostname | `customer-churn-demo.duckdns.org` |
| Web server | Nginx |
| TLS | Let's Encrypt / Certbot |
| API internal port | `8000` |
| CloudWatch log group | `/customer-churn/api` |

Do not add AWS account IDs, access keys, private keys, or security-sensitive connection strings to this document.

## 2. Request path

Browser → HTTPS/DNS → Nginx on EC2 → static frontend or `/api/` reverse proxy → FastAPI container on `127.0.0.1:8000` → model pipeline → JSON response.

## 3. Deployment steps — conceptual release procedure

The public site is accessed over HTTPS through Nginx. Nginx serves the static frontend and forwards `/api/` requests to FastAPI at `127.0.0.1:8000`; the API port is an internal host service and should not be exposed to the public internet. The following describes the release flow. Use the project's actual scripts/commands in the repository as the authoritative command reference; exact commands are intentionally not fabricated here.

1. Review source changes and confirm the model artifact and input schema are compatible.
2. Run available unit and integration tests.
3. Build the Docker image using the repository's Dockerfile.
4. Tag and push the image to the `customer-churn-api` ECR repository.
5. Connect to the EC2 host using the approved secure access method.
6. Authenticate Docker to ECR using the instance's configured IAM role/profile.
7. Pull the intended image tag and restart the API container using the documented deployment configuration.
8. Confirm the container is running and the API health endpoint responds.
9. Confirm Nginx serves the frontend and proxies API requests correctly.
10. Verify HTTPS and execute an end-to-end synthetic prediction.
11. Inspect CloudWatch logs, metrics, dashboard, and alarm states.
12. Record release tag, commit hash, deployment date, and test evidence.

## 4. Local execution

The exact local run commands and dependency installation steps must be copied from the current repository README, requirements file, and Docker configuration. Ensure the model artifact path and environment variables match the application. Do not run against production credentials or real customer records during an academic demonstration.

## 5. Operational checks

- EC2 instance is in the Running state.
- Docker container is running and restarts as expected.
- API health route responds with `status: healthy`.
- Frontend is reachable over HTTPS.
- A valid synthetic input returns an expected response.
- CloudWatch log group receives recent events.
- Dashboard metrics are populated.
- Security group exposes only intended public web ports (HTTP/HTTPS); verify inbound TCP/8000 is not publicly accessible. The container should preferably bind host port 8000 to `127.0.0.1`.
- Certificate renewal configuration remains active.

## 6. Stop / cost-control procedure

The website runs on the cloud EC2 instance, not on the developer's laptop. Closing the laptop does not stop the cloud service. AWS charges may continue while billable resources remain active. When the public demo is no longer needed, review and stop/terminate the EC2 instance and separately review attached EBS volumes, public IPv4 allocation, ECR storage, and CloudWatch usage. Confirm the desired data/resource retention before deleting anything.

## 7. CloudWatch retention

The log group `/customer-churn/api` has a 7-day retention setting. Older log events are deleted according to this retention policy. This setting does not stop the API or website after seven days.
