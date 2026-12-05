# Project Plan

## 1. Delivery approach

The team followed a staged project approach: planning, research and requirements, system analysis/design, implementation, and final testing/reporting. Work was divided by technical responsibility, with integration required across the data, model, cloud, and deployment components.

## 2. Schedule and milestones

The dates below reproduce the DEPI schedule supplied for the project. They are planned milestone windows, not proof that every document was submitted on its due date.

| Work package | DEPI start | DEPI deadline | Main outputs |
|---|---:|---:|---|
| Project Planning & Management | 2 Oct 2026 | 16 Oct 2026 | Proposal, plan, roles, risks, KPIs |
| Literature Review | 9 Oct 2026 | 16 Oct 2026 | Research review and references |
| Requirements Gathering | 9 Oct 2026 | 16 Oct 2026 | Stakeholders, use cases, requirements |
| System Analysis & Design | 9 Oct 2026 | 6 Nov 2026 | Architecture, diagrams, data and UI design |
| Implementation (Source Code & Execution) | 16 Oct 2026 | 30 Nov 2026 | Working source code and deployment |
| Final Presentation, Testing & Reports | 16 Oct 2026 | 4 Dec 2026 | Test evidence, report, presentation |

## 3. Milestones

| Milestone | Evidence / acceptance condition |
|---|---|
| M1 — Project scope agreed | Proposal and team responsibilities reviewed |
| M2 — Data understanding complete | Dataset dimensions, target distribution, cleaning notes, and EDA available |
| M3 — Model selected | Model artifact and evaluation metrics available |
| M4 — API operational | Health endpoint and prediction request work locally/in deployment |
| M5 — Cloud deployment operational | Website reachable over HTTPS and prediction path works end to end |
| M6 — Monitoring configured | CloudWatch log group, metrics, dashboard, and alarms exist |
| M7 — Final documentation | Documents, test evidence, user instructions, and presentation assembled |


## 3A. DEPI course-week roadmap from the supplied Plan.png

The supplied DEPI lifecycle graphic gives the following week-based sequence. These course-week labels are separate from the date windows above and from the relative four-week work packages in the proposal template.

| DEPI lifecycle stage | Week shown in supplied roadmap |
|---|---:|
| Team Formation & Planning | Week 5 |
| Instructor Review | Week 7 |
| Gathering Requirements | Weeks 9-10 |
| Analysis & Design | From Week 12 |
| Implementation | Week not specified in the graphic |
| Testing | Week not specified in the graphic |
| Release & Final Presentation | Week 21 |

The graphic does not specify the exact week number for Implementation or Testing. Do not infer one.

## 4. Work allocation

| Team member | Assigned responsibility | Main expected outputs |
|---|---|---|
| Tasneem | Data Engineering | Data ingestion/cleaning, validation, and data preparation artifacts |
| Abd Almoneim | Machine Learning | EDA/modeling support, training pipeline, model artifact, and evaluation outputs |
| Gehan | AWS & MLOps | Cloud infrastructure and MLOps-related integration/configuration |
| Ammar | Deployment & Monitoring | API/frontend deployment integration, container release, Nginx/HTTPS, CloudWatch monitoring, and deployment documentation |

The table records the team's stated role split. Individual contribution evidence should be linked to repository commits, notebooks, scripts, and deployment records before submission.

## 5. Resource allocation

| Resource | Use |
|---|---|
| IBM Telco Customer Churn sample dataset | Training, validation, and evaluation |
| Python data/ML libraries | Cleaning, analysis, preprocessing, and modeling |
| FastAPI | Model-serving API |
| Docker | Container packaging/runtime |
| Amazon ECR | Container image storage |
| Amazon EC2 | Hosting the running application |
| Nginx | Static frontend hosting and reverse proxy |
| DuckDNS + Let's Encrypt | Hostname and HTTPS certificate |
| Amazon CloudWatch | Logs, metrics, dashboard, and alarms |
| GitHub | Source and documentation collaboration |

## 6. Dependencies

- Data Engineering outputs must be stable before final model training.
- The selected model artifact and its expected feature schema must be available before API integration.
- Deployment requires the API source, model artifact, container build, and AWS permissions.
- Monitoring depends on the API emitting log events that match the configured metric-filter patterns.
- Final documentation depends on verifying the deployed endpoints, current repository contents, and actual test outcomes.

## 7. Change management

Changes affecting the input schema, serialized model, prediction threshold, API contract, Docker image, or AWS resources should be reviewed by the responsible team members. Record the reason, date, affected files/resources, test evidence, and commit reference. Never commit credentials or private environment files.
