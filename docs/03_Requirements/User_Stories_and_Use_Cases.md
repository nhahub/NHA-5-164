# User Stories and Use Cases

## User stories

| ID | User story | Acceptance condition |
|---|---|---|
| US-01 | As a demonstration user, I want to enter customer attributes so I can request a churn prediction. | The interface accepts a valid record and submits it to the API. |
| US-02 | As a demonstration user, I want to see the prediction result and model score so I can understand the output. | The UI displays the returned classification and score without implying calibration. |
| US-03 | As a demonstration user, I want clear validation feedback when I enter invalid values. | Invalid input is rejected with a readable error and does not crash the service. **To verify** |
| US-04 | As an evaluator, I want to check application health so I can confirm the API is running. | `GET /api/health` returns a healthy status and selected model information. |
| US-05 | As a developer, I want application logs and operational metrics so I can investigate service problems. | Logs and configured metrics are visible in CloudWatch. |
| US-06 | As a project maintainer, I want repeatable container deployment so I can release the application to EC2. | A tagged image can be pulled from ECR and started on the EC2 host. |

## Use cases

### UC-01 — Predict customer churn

- **Primary actor:** Demonstration user.
- **Preconditions:** Website is reachable; API container is running; model artifact is loaded.
- **Trigger:** User submits a completed customer form.
- **Main flow:**
  1. User enters the supported customer features.
  2. Frontend validates required form values where implemented.
  3. Frontend sends a request to the prediction endpoint documented by the running FastAPI OpenAPI schema.
  4. API validates/decodes the request and passes the features to the loaded pipeline.
  5. Model produces a score and class decision using the configured threshold.
  6. API returns the response.
  7. Frontend displays the result.
- **Alternative flow:** If the request is invalid or the service fails, the UI should display an error. Exact validation/error behavior must be confirmed by test.
- **Postcondition:** A result is displayed; application logging may record the request event according to the implemented logger.

### UC-02 — Check service health

- **Primary actor:** Evaluator or monitoring user.
- **Trigger:** User or monitoring process sends `GET /api/health`.
- **Main flow:** API responds with a health status and selected-model metadata.
- **Observed response example:** `{"status":"healthy","selected_model":"random_forest","threshold":0.3290680662655575}`.

### UC-03 — Monitor the deployed service

- **Primary actor:** Project maintainer.
- **Preconditions:** CloudWatch log group, metric filters, dashboard, and alarms are configured.
- **Main flow:** Maintainer opens CloudWatch, reviews logs and dashboard widgets, then inspects alarm state/history when a threshold is crossed.
- **Limitation:** No SNS email/SMS notification integration is recorded.
