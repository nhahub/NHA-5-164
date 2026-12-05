# System Architecture

## 1. Architecture overview

The project uses a containerized, single-host deployment with a web frontend and a Python inference API.

1. A browser opens `https://customer-churn-demo.duckdns.org`.
2. Nginx on the EC2 host serves the static HTML/JavaScript frontend.
3. API requests routed under `/api/` are reverse-proxied by Nginx to the API container on the host's loopback interface at port `8000`.
4. FastAPI receives the request and calls the loaded Random Forest pipeline.
5. The API returns a classification result and a model score to the frontend.
6. Application logs are delivered to the CloudWatch Log Group `/customer-churn/api`.
7. CloudWatch metric filters create request-count and server-error metrics. The dashboard shows application and EC2 metrics; alarms evaluate CPU and server-error conditions.

## 2. Deployment environment

| Layer | Technology / resource | Purpose |
|---|---|---|
| DNS | DuckDNS | Public hostname `customer-churn-demo.duckdns.org` |
| TLS | Let's Encrypt / Certbot | HTTPS certificate; automatic renewal configured |
| Compute | Amazon EC2 `t3.small`, region `us-east-1` | Runs the deployed application |
| Container registry | Amazon ECR repository `customer-churn-api` | Stores the Docker image (`1.0` tag recorded) |
| Container runtime | Docker | Runs API container `customer-churn-api` |
| Backend | FastAPI | Validates/handles requests and serves inference/health routes |
| Model | Random Forest pipeline artifact | Produces churn score and class |
| Web server / reverse proxy | Nginx | Serves frontend and proxies `/api/` to local API port 8000 |
| Monitoring | Amazon CloudWatch | Logs, custom metrics, dashboard, alarms |
| Source control | GitHub | Stores team source and documentation |

## 3. Architecture style

The current system is best described as a **single-host, containerized web application with a separate inference API process**, rather than a microservices platform. The frontend and API have distinct responsibilities, but the deployed backend and web server reside on one EC2 instance.

## 4. Network and security notes

- Public browser traffic uses HTTPS on port 443; HTTP on port 80 may be used for redirection to HTTPS.
- Nginx proxies API traffic to `127.0.0.1:8000` on the EC2 host.
- Verify the EC2 security group permits only required public ingress. Port 8000 should not be open to the internet if the proxy design is used.
- The API currently has no recorded authentication or rate limiting. The demo must use synthetic/sample inputs only.

## 5. Monitoring architecture

- Log group: `/customer-churn/api`.
- Retention: 7 days.
- Metric filter `CustomerChurnRequestCount`: pattern `{ $.event = "http_request" }`, metric `RequestCount` in namespace `CustomerChurn/API`.
- Metric filter `CustomerChurnServerErrors`: pattern `%status_code.*5[0-9][0-9]%`, metric `ServerErrors`.
- Dashboard: `Customer-Churn-Monitoring`.
- Dashboard widgets include EC2 CPU utilization, request count, server errors, and network in/out.
- Alarm `Customer-Churn-High-CPU`: average CPU >80% for two consecutive 300-second periods.
- Alarm `Customer-Churn-API-ServerErrors`: server errors >0 for a 60-second period.
- No SNS email/SMS notification subscription is recorded.

## 6. Operational limitations

The design is suitable for a small educational demonstration. It is not a high-availability production architecture: one EC2 instance is a single point of failure; there is no load balancer, autoscaling group, managed database, authentication gateway, WAF, or formal disaster-recovery process recorded.
