# API Documentation

## 1. Overview

The FastAPI service loads the serialized Random Forest pipeline and its matching `metrics.json` and `input_contract.json` at startup. It exposes a health endpoint and a prediction endpoint. The API runs inside the EC2 host on port `8000`; the public Nginx reverse proxy forwards the `/api/` prefix to the corresponding FastAPI route.

## 2. Base URLs and routes

| Public route | Method | FastAPI route | Purpose |
|---|---|---|---|
| `https://customer-churn-demo.duckdns.org/api/health` | GET | `/health` | API health and selected model metadata |
| `https://customer-churn-demo.duckdns.org/api/predict` | POST | `/predict` | Validate customer records and return churn score/class |

The FastAPI service also defines `/` and `/docs` internally. The exact external Swagger UI path depends on the active Nginx configuration; the two public API routes above are the routes recorded in the deployed frontend flow.

## 3. Health endpoint

**Method:** `GET`  
**Internal path:** `/health`  
**Public path:** `/api/health`

Example observed response:

```json
{
  "status": "healthy",
  "selected_model": "random_forest",
  "threshold": 0.3290680662655575
}
```

## 4. Prediction endpoint

**Method:** `POST`  
**Internal path:** `/predict`  
**Public path:** `/api/predict`  
**Content-Type:** `application/json`

The request body can be either one JSON object or a non-empty JSON array of objects. Every object must contain exactly these 19 features (no missing or extra fields):

`gender`, `SeniorCitizen`, `Partner`, `Dependents`, `tenure`, `PhoneService`, `MultipleLines`, `InternetService`, `OnlineSecurity`, `OnlineBackup`, `DeviceProtection`, `TechSupport`, `StreamingTV`, `StreamingMovies`, `Contract`, `PaperlessBilling`, `PaymentMethod`, `MonthlyCharges`, and `TotalCharges`.

The authoritative values, numeric constraints, and allowed categories are in `models/input_contract.json`. `customerID` and `Churn` must not be supplied. Numeric strings are accepted for numeric fields. Blank or null `TotalCharges` is accepted only when `tenure` is zero, in which case it is converted to `0.0`.

Example request (one customer):

```json
{
  "SeniorCitizen": 0,
  "tenure": 12,
  "MonthlyCharges": 65.0,
  "TotalCharges": 780.0,
  "gender": "Female",
  "Partner": "No",
  "Dependents": "No",
  "PhoneService": "Yes",
  "MultipleLines": "No",
  "InternetService": "DSL",
  "OnlineSecurity": "No",
  "OnlineBackup": "Yes",
  "DeviceProtection": "No",
  "TechSupport": "No",
  "StreamingTV": "Yes",
  "StreamingMovies": "No",
  "Contract": "Month-to-month",
  "PaperlessBilling": "Yes",
  "PaymentMethod": "Electronic check"
}
```

Example response (the API returns a list, including for a single input):

```json
[
  {
    "row": 1,
    "churn_probability": 0.20670137979021821,
    "churn_prediction": 0,
    "threshold": 0.3290680662655575,
    "selected_model": "random_forest"
  }
]
```

`churn_probability` is the model's score for class `Churn=1`; it has not been demonstrated to be a calibrated real-world probability. `churn_prediction` is `1` when the score is greater than or equal to the stored threshold, otherwise `0`.

## 5. Status codes and error handling

| HTTP status | Meaning |
|---|---|
| `200` | Health or prediction request succeeded |
| `422` | Invalid payload, missing/extra field, unsupported category, or invalid numeric value |
| `500` | Prediction failed due to an unexpected internal error; details are written to API logs, not returned to the client |

FastAPI may also return a validation response for malformed request bodies before the prediction handler runs.

## 6. Security and limitations

The current academic demo has no application-level authentication or rate limiting. Do not send personal, confidential, or production customer data. The API middleware logs request metadata and latency, not customer request bodies. Keep the internal API port private to the host/reverse-proxy design; only the intended web ports should be internet-facing.
