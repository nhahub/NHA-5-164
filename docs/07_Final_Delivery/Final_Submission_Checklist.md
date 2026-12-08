# Final DEPI Submission Checklist

Review date: 8 December 2026. Integrated delivery baseline: `58bbea1`; default branch `ammar-deployment-monitoring`. Checked items indicate verified file presence or the specific recorded test, not independent validation of everything.

## Required deliverables
- [x] Integrated data, EDA, ML, serving, frontend, dashboard and deployment source.
- [x] [Final presentation](../../presentation/Customer_Churn_MLOps_Presentation.pptx).
- [x] [Final infographic](../../infographic/Customer_Churn_MLOps_Infographic.jpeg).
- [x] [Project documentation](../README.md), including proposal DOCX/PDF, plan, Gantt, risks, KPIs, team roles, literature review, requirements, architecture, schema, diagrams, API documentation, test plan, final report and user manual.
- [ ] Independently verify presentation and infographic branding, dimensions and visual content; compliance is team-confirmed.
- [ ] Actual lecturer feedback and official grading rubric, when available.

## Technical validation
- [x] Original 31 tests pass in a fresh pinned Python 3.13 environment.
- [x] Seven additional API integration tests pass; full suite 38/38.
- [x] Local Docker build (cached layers), startup, health and prediction succeed.
- [x] Public HTTPS API health and synthetic prediction succeed.
- [x] Repository CI workflow configured.
- [ ] Verify GitHub Actions execution and results after push.
- [ ] Verify live EC2 security group, localhost binding and active Nginx configuration.
- [ ] Capture AWS console and browser evidence, including CloudWatch dashboard, logs, metrics and alarms.
- [ ] Verify mobile/browser UI and actual SageMaker execution if claimed.
- [ ] Verify Mermaid rendering and individual contribution evidence if required.
- [ ] Record final reviewed commit and assessor sign-off.

See [verification record](../../evidence/README.md) and [JUnit report](../../evidence/test-results.xml). AWS delivery is manual. Optional video is not required by the recorded mapping.
