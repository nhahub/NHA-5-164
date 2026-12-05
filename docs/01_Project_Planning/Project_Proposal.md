# Project Proposal

**Project:** Customer Churn Prediction & MLOps on AWS  
**Project type:** Academic / DEPI team project  
**Team size:** 4 members  
**Project Team Leader:** Ammar Mobark (Deployment & Monitoring).  
**DEPI Track:** AWS & ML Engineer.  
**Official scholarship repository:** https://github.com/nhahub/NHA-5-164 (confirmed by the team leader as the assigned project repository).

## Objective

Build and deploy an end-to-end machine-learning demonstration that predicts customer churn from a customer record, exposes the prediction through a web interface and FastAPI service, and monitors the deployed application using AWS services.

## Description

The project uses the IBM Telco Customer Churn sample dataset (7,043 records in the raw dataset). The team prepares and explores the data, trains and evaluates candidate classifiers, and serves the selected Random Forest pipeline through a web application. A user enters customer and service attributes and receives a predicted churn class with a model score. The application is hosted on Amazon EC2; Docker packages the API, Amazon ECR stores the image, Nginx serves the frontend and reverse-proxies API requests, DuckDNS provides the hostname, and Let's Encrypt provides HTTPS. Amazon CloudWatch stores application logs and provides metrics, a dashboard, and alarms. The current demo does not use a separate relational or NoSQL customer database.

## Tools & Design

Data preparation and exploratory analysis -> preprocessing and Random Forest inference pipeline -> FastAPI backend -> HTML/CSS/JavaScript frontend -> Docker container -> Amazon ECR -> Amazon EC2 -> Nginx reverse proxy and HTTPS -> CloudWatch logging and monitoring. The solution is a single-host containerized web application, not a microservices cluster.

## Technologies to Use

Python, Pandas, NumPy, scikit-learn, joblib, FastAPI, HTML, CSS, JavaScript, Docker, Amazon ECR, Amazon EC2, Amazon CloudWatch, Nginx, DuckDNS, Let's Encrypt/Certbot, and GitHub. Keep only technologies confirmed in the actual repository and deployed environment.

## Team Members & Responsibilities

| Member | Role | Responsibilities |
|---|---|---|
| Tasneem | Data Engineering | Dataset inspection, cleaning/preparation, data validation, and data-preparation documentation. |
| Abd Almoneim | Machine Learning | EDA support, model training/comparison, model pipeline artifact, and evaluation results. |
| Gehan | AWS & MLOps | AWS infrastructure and cloud/MLOps integration and configuration. |
| Ammar | Project Team Leader; Deployment & Monitoring | Team coordination and official DEPI representation, plus API/frontend deployment integration, Docker/ECR/EC2 release, Nginx/HTTPS, CloudWatch monitoring, and deployment documentation. |

**Project Team Leader:** Ammar Mobark (Deployment & Monitoring), designated as the team's official representative and submission coordinator.

## Four-Week Work Plan

The four weeks below are relative project work packages required by the supplied proposal template. They are not the DEPI course week numbers shown in the official project roadmap. Confirm actual calendar dates and completion records before presenting them as historical execution dates.

### Week 1 - Project Scope, Data Understanding & Initial Design

- All members: agree the problem statement, scope, deliverables, and responsibilities.
- Tasneem: inspect the dataset and data quality; prepare the initial cleaning workflow and schema.
- Abd Almoneim: review target distribution, contribute EDA, and identify candidate classifiers.
- Gehan: draft AWS hosting/integration architecture and identify required resources.
- Ammar: define the user flow, frontend/API integration, deployment, and monitoring needs.

**Deliverables:** project scope/proposal, initial data-quality and EDA notes, initial architecture, and responsibility allocation.

### Week 2 - Data Pipeline, Model Development & API Prototype

- Tasneem: finalize prepared-data structure and communicate the 19-feature schema.
- Abd Almoneim: train/compare candidate models, evaluate results, and package the selected Random Forest pipeline and threshold.
- Gehan: prepare the AWS deployment foundation (compute, registry, IAM, and networking).
- Ammar: integrate model serving with FastAPI, define the browser/API flow, and prepare the containerized application.

**Deliverables:** prepared dataset and schema, model artifact and recorded metrics, API/frontend prototype, and deployment foundation.

### Week 3 - Cloud Deployment, HTTPS & Monitoring

- Gehan: support AWS resource configuration and cloud/MLOps integration.
- Ammar: publish the API image to ECR, deploy it on EC2, configure Nginx/HTTPS, and connect frontend to API.
- Abd Almoneim: verify model-artifact compatibility and prediction/threshold handling.
- Tasneem: validate serving inputs against the model feature schema.

**Deliverables:** public HTTPS demo, running prediction service, API health check, end-to-end prediction, and configured CloudWatch logs/metrics/dashboard/alarms.

### Week 4 - Testing, Documentation & Final Delivery

- All members: review integrated behavior, document contributions, and prepare the final demonstration.
- Tasneem: finalize data-preparation documentation and data-quality evidence.
- Abd Almoneim: finalize model evaluation, limitations, and reproducibility notes.
- Gehan: review AWS deployment configuration and monitoring evidence.
- Ammar: run deployment/health/prediction checks, finalize operational documentation, and coordinate GitHub upload.

**Deliverables:** test plan and dated test evidence, technical/API documentation, user manual, final report, final presentation, one-slide infographic, and final repository commit.

## Items to Confirm Before Submission

1. The team leader confirms that `nhahub/NHA-5-164` is the assigned scholarship repository. The team must retain access and keep the final submission files on the required branch or merge them as directed by DEPI.
2. Add the completed presentation and infographic files to the approved GitHub repository; the team confirms both are ready and comply with the supplied specifications.
3. Replace this relative four-week work package with actual dates if the original proposal record requires historical dates.
4. Confirm exact cleaning/duplicate handling, API schema, and test results against code and live evidence.
5. Add lecturer feedback and the official grading rubric when received.

## Scope Limitations

The application does not currently use a relational/NoSQL customer database. A formal CI/CD pipeline, authentication, rate limiting, automated retraining, and SNS alarm notifications are not recorded as implemented. The displayed model score is not established as a calibrated probability.
