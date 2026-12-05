# Software Requirements Specification (SRS)

## 1. System purpose

The system provides a web-based demonstration for predicting customer churn from a set of customer service/account attributes using a trained Random Forest pipeline.

## 2. Functional requirements

| ID | Requirement | Priority | Verification |
|---|---|---|---|
| FR-01 | The system shall present a browser-accessible customer input interface. | Must | UI demonstration |
| FR-02 | The system shall accept the supported model input features. | Must | API schema and valid request test |
| FR-03 | The API shall load and use the selected Random Forest pipeline for inference. | Must | Startup/log and prediction test |
| FR-04 | The API shall apply the configured classification threshold of approximately 0.329068. | Must | Output comparison with model logic |
| FR-05 | The API shall return the prediction result and associated model score. | Must | Prediction response test |
| FR-06 | The system shall expose a health endpoint at `GET /api/health`. | Must | Health endpoint test |
| FR-07 | The frontend shall display the prediction result returned by the API. | Must | End-to-end UI test |
| FR-08 | The application shall write operational logs to the configured logging path. | Must | CloudWatch log inspection |
| FR-09 | The deployment shall serve the public website over HTTPS. | Must | Browser/TLS test |
| FR-10 | The system shall provide CloudWatch visibility for CPU, request count, server errors, and network traffic. | Should | Dashboard inspection |
| FR-11 | The system shall define alarms for high CPU and API server errors. | Should | Alarm configuration/history |

## 3. Non-functional requirements

| ID | Category | Requirement / constraint | Status |
|---|---|---|---|
| NFR-01 | Security | Browser-to-site communication shall use HTTPS. | Implemented; certificate renewal should be checked periodically |
| NFR-02 | Security | Secrets and credentials must not be committed to GitHub or included in documentation. | Required practice |
| NFR-03 | Security | The API serving port should not be exposed publicly when Nginx is the public reverse proxy. | Verify current security group |
| NFR-04 | Security | The current public demo has no recorded authentication or rate limiting. It must use synthetic/demo data only. | Known limitation |
| NFR-05 | Performance | Proposed target: p95 normal prediction response time below 2 seconds. | Not measured |
| NFR-06 | Availability | Proposed target: at least 99% during an agreed demonstration window. | No formal uptime measurement/SLA |
| NFR-07 | Reliability | Health status should be queryable independently of the frontend. | Implemented endpoint; monitor periodically |
| NFR-08 | Maintainability | API, frontend, model artifact, and deployment configuration should remain logically separated. | Verify against current repository structure |
| NFR-09 | Observability | Logs and operational metrics should be available in CloudWatch. | Configured; retention 7 days |
| NFR-10 | Usability | The interface should clearly label the churn class and score and explain that the score is not calibrated probability. | UI wording should be checked before release |
| NFR-11 | Portability | The API should run in a Docker container with its required dependencies and model artifact. | Implemented deployment approach |
| NFR-12 | Data governance | Do not enter real personal/customer information into the unauthenticated public demonstration. | Required limitation |

## 4. Constraints and assumptions

- The model expects 19 input features derived from the prepared Telco dataset.
- The `customerID` identifier is excluded from model inputs.
- The application is a demonstration, not a production telecom decision system.
- No customer transaction database is connected.
- API prediction endpoint path and exact JSON schema must be taken from the running FastAPI OpenAPI document, not guessed in this document.

## 5. Acceptance criteria

The core demo is acceptable when the HTTPS site loads, a valid synthetic customer record produces a result through the UI, the health endpoint reports healthy, and CloudWatch shows application logs/metrics as configured. Invalid input, load/performance, authentication, and recovery acceptance tests remain to be evidenced separately.
