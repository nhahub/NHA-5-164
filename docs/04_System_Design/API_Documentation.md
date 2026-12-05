# API Documentation

## 1. Overview

The backend is a FastAPI service that loads the selected Random Forest pipeline, provides a health check, and serves customer churn predictions. The public site is fronted by Nginx. Nginx routes requests under `/api/` to the API process on `127.0.0.1:8000`.

## 2. Base URL

- Public website: `https://customer-churn-demo.duckdns.org`
- Public health route: `GET https://customer-churn-demo.duckdns.org/api/health`
- API server inside EC2: `127.0.0.1:8000`

## 3. Health endpoint

**Method:** `GET`  
**Path:** `/api/health`  
**Purpose:** Confirm API health and return the selected model metadata.

Example observed response:

```json
{
  "status": "healthy",
  "selected_model": "random_forest",
  "threshold": 0.3290680662655575
}
```

## 4. Prediction endpoint

The exact prediction route, request schema, response field names, and error responses must be copied from the running FastAPI OpenAPI schema or the source code. They are intentionally not guessed in this document.

To inspect the live API schema:

1. Open the deployed site's API documentation route as configured by the current Nginx/FastAPI setup. Common FastAPI paths are `/docs` or `/api/docs`, but the actual public path must be verified for this deployment.
2. Locate the prediction operation.
3. Record its HTTP method, exact path, required JSON fields, types, allowed values, response schema, and possible status codes here.
4. Run one valid request and one invalid request, and save redacted evidence.

### Prediction request schema reference

The model uses 19 input features after excluding `customerID`:

`gender`, `SeniorCitizen`, `Partner`, `Dependents`, `tenure`, `PhoneService`, `MultipleLines`, `InternetService`, `OnlineSecurity`, `OnlineBackup`, `DeviceProtection`, `TechSupport`, `StreamingTV`, `StreamingMovies`, `Contract`, `PaperlessBilling`, `PaymentMethod`, `MonthlyCharges`, and `TotalCharges`.

The request must match the actual FastAPI validation model exactly. Use the schema displayed by the deployed OpenAPI interface as the source of truth.

## 5. Model decision behavior

- Selected model: Random Forest pipeline.
- Recorded threshold: `0.3290680662655575`.
- The class decision is based on the configured threshold.
- Treat the returned numeric score as a model score. Calibration has not been established, so do not tell users it is a calibrated real-world probability.

## 6. Error handling

Document the exact error response codes and payloads after checking the live API schema and running invalid-input tests. At minimum, test malformed JSON, missing required fields, invalid categorical values, and API/model startup failures.

## 7. API versioning and security

No explicit versioned API path, authentication layer, or rate-limiting mechanism is recorded. The current API should be treated as a public educational demo. Do not send personal or confidential customer data.
