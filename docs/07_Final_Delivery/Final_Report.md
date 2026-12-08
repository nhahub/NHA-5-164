# Final Project Report

## Customer Churn Prediction & MLOps on AWS

**Prepared:** 5 December 2026  
**Team roles:** Data Engineering — Tasneem; Machine Learning — Abd Almoneim; AWS & MLOps — Gehan; Deployment & Monitoring — Ammar.

## Abstract

This project demonstrates an end-to-end machine-learning workflow for predicting customer churn using the IBM Telco Customer Churn sample dataset. The workflow covers data preparation and exploratory analysis, model training and evaluation, API-based inference, container packaging, cloud deployment, and operational monitoring. The selected Random Forest pipeline is exposed through a FastAPI service and a browser-based interface. The service is deployed on an Amazon EC2 instance using Docker and Amazon ECR. Nginx serves the frontend and proxies API traffic; HTTPS is provided using Let's Encrypt and a DuckDNS hostname. Amazon CloudWatch collects application logs and operational metrics and provides a monitoring dashboard and alarms.

## 1. Introduction

Customer churn is a relevant business problem for subscription services. A model can help identify records that resemble historical churn cases and support prioritization for further review. This project focuses on creating a demonstrable technical system rather than an autonomous retention decision platform.

## 2. Problem statement and objectives

The project addresses the need to transform a tabular customer dataset and a trained churn classifier into a web-accessible, monitored inference service. Objectives include preparing the data, evaluating candidate models, selecting and packaging a model, exposing predictions through an API/UI, deploying to AWS, and monitoring the deployed service.

## 3. Dataset and preparation

The raw IBM Telco Customer Churn sample contains 7,043 records and 21 columns. The `customerID` field is excluded from the model features, leaving 19 predictors and the `Churn` target. The recorded class counts are 5,174 non-churn and 1,869 churn cases (approximately 26.54% churn). `TotalCharges` was converted to numeric, and the prepared data was reported to contain no remaining missing values. Earlier EDA reported 22 duplicate-like rows; the final validation rejects duplicate IDs and full raw duplicates before removing `customerID`, rather than silently deleting rows.

## 4. Modeling and evaluation

The deployed model is a Random Forest pipeline with a recorded decision threshold of `0.3290680662655575`.

| Metric | Result |
|---|---:|
| Accuracy | 77.483% |
| Precision | 56.232% |
| Recall | 69.039% |
| F1-score | 61.981% |
| ROC-AUC | 84.069% |
| Average Precision | 67.087% |

Confusion matrix (actual rows / predicted columns):

| | Predicted No Churn | Predicted Churn |
|---|---:|---:|
| Actual No Churn | 625 | 151 |
| Actual Churn | 87 | 194 |

The target is imbalanced, so accuracy alone is insufficient. Precision and recall describe different error trade-offs. The recorded threshold is a classification threshold; the model score should not be called a calibrated probability. Project notes indicate that Gradient Boosting had a higher Average Precision among candidates but was not eligible under the final selection process. Include the exact model comparison/eligibility evidence from the training artifacts in the final assessed version.

**Evaluation caveat:** Project records indicate that the test data had been inspected in earlier iterations and EDA was performed before the data split. The reported values should therefore be described as project-reported evaluation results, not as an untouched independent external validation.

## 5. System architecture and implementation

The deployed system consists of:

- HTML/JavaScript frontend served by Nginx.
- FastAPI inference service running in a Docker container.
- Random Forest pipeline loaded by the API.
- Amazon ECR image repository `customer-churn-api`.
- Amazon EC2 `t3.small` host in `us-east-1`.
- DuckDNS hostname and Let's Encrypt HTTPS.
- Amazon CloudWatch logs, custom metrics, dashboard, and alarms.

The public API health endpoint is `GET /api/health`. An observed healthy response reports `status=healthy`, `selected_model=random_forest`, and the configured threshold. The prediction route and exact request/response schema should be taken from the deployed OpenAPI schema.

## 6. Deployment and monitoring

The container image is stored in ECR and runs on EC2. Nginx serves the frontend and reverse-proxies `/api/` requests to the API process on `127.0.0.1:8000`. HTTPS is configured for `customer-churn-demo.duckdns.org` using Let's Encrypt, with automatic renewal configured.

CloudWatch uses the log group `/customer-churn/api` with a 7-day retention period. Metric filters create `RequestCount` and `ServerErrors` metrics in the `CustomerChurn/API` namespace. The `Customer-Churn-Monitoring` dashboard includes CPU utilization, request count, server errors, and network traffic. Alarms are configured for CPU above 80% for two consecutive 5-minute periods and server errors greater than zero in a 60-second period. No SNS email/SMS notifications are recorded.

## 7. Testing

The website and end-to-end prediction flow were confirmed working over HTTPS in the project demonstration. The health endpoint returned a healthy status. The frontend was also repaired after a malformed HTML deployment issue and was subsequently confirmed working.

The final submission should attach dated evidence for the latest build: HTTPS page, health endpoint response, a synthetic prediction, CloudWatch recent log events/dashboard, and alarm configuration. Invalid-input, malformed-request, load/performance, responsive UI, public-port exposure, and alert-notification checks are listed as pending verification unless a test record is added.

## 8. Security and limitations

- The demonstration does not have recorded user authentication or rate limiting.
- Use only synthetic/example records; do not enter real personal or confidential customer data.
- Verify the EC2 security group does not expose port 8000 publicly.
- The application runs on a single EC2 instance; it does not provide high availability or autoscaling.
- There is no connected live customer database or CRM/retention workflow.
- Model drift monitoring and automated retraining are not implemented.
- Model score calibration and business-profit optimization are not established.
- CloudWatch log retention is 7 days; archive logs separately for longer retention.
- Repository CI is defined for tests and Docker validation; a successful GitHub run remains to be verified. Cloud deployment is manual and SNS notifications are not recorded.

## 9. Future improvements

1. Validate on fresh, representative telecom data.
2. Add calibration and threshold selection based on business costs.
3. Add authentication, authorization, rate limiting, and stronger API security.
4. Add request-success metrics, structured error tracking, and SNS notifications.
5. Add CI/CD, automated integration tests, image scanning, and rollback procedures.
6. Add model versioning, drift evaluation, and controlled retraining.
7. Add a business pilot measuring retention campaign effectiveness and profit uplift.
8. Consider a load balancer, autoscaling, and multi-instance architecture for production scale.

## 10. Conclusion

The project demonstrates a complete academic path from churn data preparation and model evaluation to a deployed web inference service with cloud monitoring. It provides a working example of model serving and basic MLOps/operations practices on AWS. The solution is a prototype; the limitations above must be addressed before production use.

## 11. Final verification update — 8 December 2026

All 38 local tests passed (3.16 seconds, two dependency deprecation warnings). The local Docker API and public HTTPS API both returned a healthy status and the reference synthetic prediction: score `0.20670137979021821`, threshold `0.3290680662655575`, class `0` (No Churn). Docker logs showed HTTP 200 for both local requests. See [evidence record](../../evidence/README.md). AWS console evidence and GitHub Actions run verification remain pending.
