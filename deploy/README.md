# AWS Deployment Templates

These files are reusable references for the project deployment. They are not a one-click installer. Replace account/bucket placeholders in your private environment and confirm the current AWS resources before reuse.

## Included files

- `ec2-user-data.sh`: installs Docker, starts SSM Agent, signs in to ECR through the EC2 instance role, pulls the image, and starts FastAPI with CloudWatch logging.
- `nginx/customer-churn-demo.conf.template`: reference Nginx server block for HTTPS, static frontend serving, and `/api/` reverse proxying.
- `block-device-mapping.json`: encrypted 10 GB gp3 root disk with delete-on-termination.
- `iam/`: EC2 trust and scoped CloudWatch Logs policy templates.
- `cloudwatch/`: metric filters and dashboard template.
- `publish-dashboard.ps1`: publishes the dashboard for a selected EC2 instance.
- `create-alarms.ps1`: creates CPU and server-error alarms.

## Network design

The public entry point is Nginx over HTTPS on TCP/443 (with TCP/80 used for redirect/ACME as configured). FastAPI listens inside the EC2 host on port 8000. The User Data template binds host port 8000 to `127.0.0.1` only so Nginx can reach it locally. Do not expose inbound TCP/8000 to the internet.

## IAM and secrets

Attach the instance role policies needed for ECR image pulls, Systems Manager access, and CloudWatch Logs delivery. Replace `__AWS_ACCOUNT_ID__` in the policy template before applying it. Do not place AWS access keys, tokens, or private keys in User Data or repository files. Use the EC2 instance role.

## CloudWatch

Pre-create `/customer-churn/api` and configure its retention (7 days was used in this project) because the Docker logging driver is configured not to create the log group. The dashboard template requires the actual EC2 instance ID.

## Important

The Nginx file is a reference template. Check the installed Nginx version, current certificate paths, and deployed frontend files before replacing an active server block. The project includes a SageMaker pipeline definition, but the verified live inference service was FastAPI on EC2, not a SageMaker real-time endpoint.
