# Final Presentation Outline

Suggested 12-slide structure for the final presentation:

1. **Title and Team** — Project name, DEPI track, team members, role split.
2. **Business Context** — What customer churn means and why it matters.
3. **Problem Statement and Objectives** — The technical problem and project scope.
4. **Dataset and Data Preparation** — Source, 7,043 records, 21 raw columns, target distribution, cleaning notes.
5. **Exploratory Analysis** — Key EDA observations with verified notebook charts.
6. **Modeling Approach** — Candidate models, preprocessing, model-selection approach, threshold.
7. **Model Evaluation** — Accuracy, precision, recall, F1, ROC-AUC, Average Precision, confusion matrix, limitations.
8. **System Architecture** — Frontend, Nginx, FastAPI, Random Forest, Docker, ECR, EC2.
9. **Deployment Demonstration** — HTTPS website and a synthetic prediction walkthrough.
10. **Monitoring and Operations** — CloudWatch logs, metrics, dashboard, alarms, and 7-day log retention.
11. **Testing, Risks, and Limitations** — Verified tests, pending checks, security and dataset constraints.
12. **Conclusion and Future Work** — What was achieved and next steps.

## Presentation evidence checklist

- Use screenshots from the actual deployed system.
- Use exact model metrics from the recorded evaluation artifacts.
- Show one synthetic prediction only.
- Explain score versus calibrated probability accurately.
- Do not claim a database, CI/CD, authentication, autoscaling, notifications, or production SLA unless implemented and evidenced.
