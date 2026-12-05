# AWS Architecture Reference

## Verified serving architecture

The public web application is hosted on one Amazon EC2 instance. Nginx serves the static frontend and forwards public `/api/` requests to FastAPI running in a Docker container on the same host. The container image is stored in Amazon ECR. The public hostname uses DuckDNS, HTTPS is provided by Let's Encrypt/Certbot, and application logs and operational metrics are sent to Amazon CloudWatch.

```text
Browser
  | HTTPS 443 (HTTP 80 redirects to HTTPS)
  v
DuckDNS hostname
  v
Nginx on EC2
  |-- static HTML/CSS/JavaScript frontend
  |-- /api/* reverse proxy
         v
     127.0.0.1:8000 (FastAPI in Docker)
         v
     Random Forest model + input contract

EC2/Docker logs --> CloudWatch Logs
CloudWatch metric filters --> custom metrics --> dashboard and alarms
Amazon ECR --> stores the versioned API image pulled by EC2
```

## Services and roles

| Service | Role in the project |
|---|---|
| Amazon EC2 | Runs the Nginx frontend web server and Docker-hosted API |
| Amazon ECR | Stores the API container image (`customer-churn-api:1.0`) |
| IAM instance role | Grants EC2 the required ECR pull, Systems Manager, and CloudWatch Logs permissions |
| Amazon CloudWatch Logs | Stores API request/error log events in `/customer-churn/api` |
| CloudWatch metric filters | Create request-count and server-error metrics |
| CloudWatch dashboard and alarms | Show CPU, request, error, and network metrics and alert on thresholds |
| DuckDNS | Provides the public hostname |
| Let's Encrypt / Certbot | Provides and renews the HTTPS certificate |

## Related workflow assets

The repository also contains S3 configuration templates and a SageMaker pipeline definition for data processing/training/evaluation/model registration. These are workflow assets, not proof that a SageMaker real-time endpoint is serving predictions. The verified live inference service is FastAPI on EC2.

## Network and security

- Public access should be limited to the Nginx web ports TCP/80 and TCP/443.
- FastAPI port 8000 should be bound to `127.0.0.1` on the host and not exposed in the public security group.
- The currently active EC2 security group must be inspected before final sign-off; its live state is not independently verified by this document.
- The demo has no application authentication or rate limiting; use synthetic data only.
