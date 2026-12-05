# Deployment and Monitoring Record

## Deployed path

The project team confirmed that the public demo is operational at `https://customer-churn-demo.duckdns.org`. Nginx serves the frontend and proxies `/api/` requests to FastAPI on `127.0.0.1:8000`. The API container image is stored in Amazon ECR and runs on Amazon EC2 (`t3.small`, `us-east-1`). HTTPS uses Let's Encrypt/Certbot.

## Public routes

- `GET https://customer-churn-demo.duckdns.org/api/health`
- `POST https://customer-churn-demo.duckdns.org/api/predict`

Internally, FastAPI exposes `/health` and `/predict`. Nginx strips the `/api/` prefix when proxying to the app.

## CloudWatch configuration recorded by the team

- Log group: `/customer-churn/api`.
- Retention: 7 days.
- Metric namespace: `CustomerChurn/API`.
- Metrics: `RequestCount` and `ServerErrors`.
- Dashboard: `Customer-Churn-Monitoring`.
- Alarms: `Customer-Churn-High-CPU` and `Customer-Churn-API-ServerErrors`.
- No SNS email/SMS action is recorded.

## Security checks before final presentation

1. Confirm the EC2 security group permits only the intended public web ports (HTTP/HTTPS).
2. Confirm inbound TCP/8000 is absent from the public security group.
3. Confirm the container host binding is localhost-only if redeploying (`127.0.0.1:8000:8000`).
4. Confirm the current Nginx config points to the certificate paths and static frontend actually installed on EC2.
5. Do not upload AWS keys, private keys, `.env`, account identifiers, or private customer data to GitHub.

The checked-in Nginx file is a reference template, not a byte-for-byte export of the live EC2 configuration. Compare it to the active server block before replacing anything.
