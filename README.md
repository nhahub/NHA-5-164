# Customer Churn Prediction & MLOps on AWS

An academic DEPI team project that prepares the IBM Telco Customer Churn sample dataset, trains and evaluates churn classifiers, and serves the selected Random Forest pipeline through a FastAPI inference service. The API is packaged with Docker, stored in Amazon ECR, and runs on Amazon EC2. Nginx serves the browser frontend and reverse-proxies `/api/` requests to FastAPI. The public demonstration uses a DuckDNS hostname and Let's Encrypt HTTPS; Amazon CloudWatch collects logs and operational metrics.

**DEPI track:** AWS & ML Engineer  
**Project Team Leader:** Ammar Mobark  
**Scholarship repository:** https://github.com/nhahub/NHA-5-164  
**Public demo:** https://customer-churn-demo.duckdns.org

## Project handover

- Written DEPI documentation: [`docs/`](docs/README.md)
- FastAPI implementation: [`api/app.py`](api/app.py)
- Docker build: [`Dockerfile`](Dockerfile)
- Model and input contract: [`models/`](models/)
- AWS / CloudWatch / Nginx deployment references: [`deploy/`](deploy/README.md)
- Data splits and model workflow: [`data/processed/`](data/processed/), [`src/`](src/), [`pipelines/`](pipelines/), [`scripts/`](scripts/), and [`notebooks/`](notebooks/)
- Automated tests: [`tests/`](tests/)
- Final presentation: [PPTX](presentation/Customer_Churn_MLOps_Presentation.pptx)
- Final infographic: [JPEG](infographic/Customer_Churn_MLOps_Infographic.jpeg)
- Frontend: [static HTML snapshot](frontend/index.html) and [Streamlit dashboard](dashboard/app.py)
- Proposal: [DOCX](docs/01_Project_Planning/Project_Proposal_Filled.docx) / [PDF](docs/01_Project_Planning/Project_Proposal_Filled.pdf)
- [Final checklist](docs/07_Final_Delivery/Final_Submission_Checklist.md) and [verification evidence](evidence/README.md)

## Team responsibilities

| Team member | Role | Main contribution |
|---|---|---|
| Tasneem | Data Engineering | Data inspection, EDA, cleaning, validation, and preparation |
| Abd Almoneim | Machine Learning | Model experimentation, selection, evaluation, and artifacts |
| Gehan &Tasneem | AWS & MLOps | AWS infrastructure, S3/IAM organization, and ML workflow integration |
| Ammar Mobark | Deployment & Monitoring / Team Leader | FastAPI serving, Docker, ECR, EC2, Nginx/HTTPS integration, CloudWatch monitoring, and submission coordination |

## Dataset and model

- Dataset: IBM Telco Customer Churn sample.
- Raw data: 7,043 rows and 21 columns.
- Model input: 19 customer features; `customerID` is excluded.
- Selected serving model: Random Forest pipeline.
- Recorded classification threshold: `0.3290680662655575`.
- The API's `churn_probability` field is a model score for class `Churn=1`; calibration as a real-world probability has not been established.

### Project-reported test metrics

| Metric | Value |
|---|---:|
| Accuracy | 77.48% |
| Precision | 56.23% |
| Recall | 69.04% |
| F1-score | 61.98% |
| ROC-AUC | 84.07% |
| Average Precision | 67.09% |

See `models/metrics.json` and `docs/02_Literature_Review/Model_Card.md`. The project report records evaluation caveats, including that earlier iterations inspected the test set and explored the full dataset before splitting; therefore these values should not be presented as independent external validation.

## Local setup

Use the pinned dependencies. Python 3.13 is the base runtime used by the API container.

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r .\src\training\requirements.txt
.\.venv\Scripts\python.exe -m pip install -r .\requirements-dev.txt
```

Run the batch prediction example:

```powershell
.\.venv\Scripts\python.exe .\src\training\predict.py --input .\models\example_request.json
```

Run the test suite:

```powershell
.\.venv\Scripts\python.exe -m pytest -q -p no:cacheprovider .\tests
```

Start the API locally:

```powershell
.\.venv\Scripts\python.exe -m uvicorn api.app:app --host 127.0.0.1 --port 8000
```

Open `http://127.0.0.1:8000/docs`. The FastAPI service defines `GET /health` and `POST /predict`. Request feature order and validation rules are defined in `models/input_contract.json`.

The `requirements-dev.txt` file adds pytest and HTTPX for the test suite. The SageMaker pipeline definition in `pipelines/` is optional and separate from the deployed EC2 inference service. To author or update that pipeline, install its AWS dependencies in a separate environment (`boto3`, `PyYAML`, and `sagemaker`) and configure the role and S3 bucket placeholders in `configs/`; its runtime execution was not verified as part of the deployed demo.

## Docker

```powershell
docker build -t customer-churn-api:1.0 .
docker run --rm -d --name customer-churn-api -p 127.0.0.1:8000:8000 customer-churn-api:1.0
Invoke-RestMethod -Uri "http://127.0.0.1:8000/health"
docker logs customer-churn-api
docker stop customer-churn-api
```

The localhost-only host binding is intentional: Nginx on the same EC2 host is the public web entry point.

## Live routes and deployment

- Website: https://customer-churn-demo.duckdns.org
- Public health check: `GET https://customer-churn-demo.duckdns.org/api/health`
- Public prediction endpoint: `POST https://customer-churn-demo.duckdns.org/api/predict`
- FastAPI internal port: `127.0.0.1:8000`

The deployment record identifies EC2 `t3.small` in `us-east-1`, ECR repository `customer-churn-api`, Nginx, Let's Encrypt HTTPS, and CloudWatch Logs/metrics/dashboard/alarms. Do not expose port 8000 publicly; verify the current EC2 security group before the final demonstration. The Nginx configuration under `deploy/nginx/` is a reference template and should be reconciled with the currently installed server block before replacing it.

CloudWatch log group: `/customer-churn/api` (7-day retention). This retention applies to logs only; it does not stop the website or EC2 instance.

## Source reproducibility note

Commit `58bbea1` contains the integrated API, model, training/evaluation, deployment templates, static frontend snapshot captured on 5 December 2026, and separate Streamlit dashboard. The active Nginx configuration and AWS security-group rules still require verification. `models/` is the canonical serving-artifact directory. The original matching artifacts under `abdalmoneim_ml/artifacts/` are retained for team contribution traceability.

## Implemented scope and limitations

- No separate relational or NoSQL database stores customer records.
- A SageMaker pipeline definition and S3 workflow support files are present, but the verified live inference deployment is FastAPI on EC2; do not claim a SageMaker real-time endpoint was deployed.
- Repository CI is defined in `.github/workflows/ci.yml` for automated tests and Docker validation. A successful GitHub Actions run is still pending verification. AWS deployment remains manual.
- No application authentication, rate limiting, automated model retraining, or SNS alarm email/SMS integration is recorded as implemented.
- Use synthetic/demo data only; do not submit personal or confidential customer data.

## Security

- Do not commit `.env`, AWS credentials, access tokens, private keys, account-specific IDs, or unredacted customer information.
- Use EC2 instance roles, not long-lived AWS keys.
- Keep port 8000 local to the EC2 host and permit only the intended public web ports.
- `joblib` artifacts are pickle-based; load only a trusted model artifact with its matching metadata and checksum.

## Final validation (8 December 2026)

- Python 3.13.17 / Windows: 38 tests passed, zero failures, two dependency deprecation warnings (3.16 seconds).
- Local Docker build completed using cached layers; the API started and returned HTTP 200 for health and synthetic prediction.
- Public HTTPS API health and synthetic prediction also succeeded, with the same model score and classification as the local container.
- See [test report](evidence/test-results.xml) and [verification record](evidence/README.md). CloudWatch evidence, live network configuration and a successful GitHub Actions run remain to be verified.
