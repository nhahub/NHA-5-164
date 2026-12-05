# Test Plan

## 1. Objective

Verify that the deployed customer churn demonstration accepts valid input, invokes the selected model, returns a result, exposes a health endpoint, serves the website over HTTPS, and produces observable operational logs/metrics.

## 2. Test levels

- **Unit tests:** Validate isolated data transformations, feature validation, threshold logic, and utility functions.
- **Integration tests:** Verify FastAPI-to-model behavior, request/response schema, and logging.
- **System tests:** Verify the integrated frontend, Nginx, API container, and model.
- **Deployment tests:** Verify EC2, Docker, ECR image deployment, DNS, and TLS.
- **Monitoring tests:** Verify CloudWatch log ingestion, metric filters, dashboard widgets, and alarms.
- **User acceptance tests:** Ask a demonstration user/evaluator to complete a prediction flow and interpret the output.

## 3. Environment

- Deployed website: `https://customer-churn-demo.duckdns.org`
- API health route: `GET /api/health`
- API container: `customer-churn-api`
- CloudWatch Log Group: `/customer-churn/api`
- Use synthetic/example values only.

## 4. Entry criteria

- Candidate release is deployed.
- Model artifact is present and loadable.
- API and frontend configuration is available.
- Test input schema is taken from the running API OpenAPI specification.

## 5. Exit criteria

- Critical health, prediction, and HTTPS checks pass.
- Any failed critical test has a documented issue and resolution or an explicit accepted limitation.
- Monitoring evidence is captured.
- No secrets or real customer data appear in evidence.

## 6. Execution evidence

A user-confirmed end-to-end demo and health response were previously observed. The individual test cases below must still be marked with a new execution date, tester, result, and evidence link for the final release. Do not mark an unexecuted test as Passed.
