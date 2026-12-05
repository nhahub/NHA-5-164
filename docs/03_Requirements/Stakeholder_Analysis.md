# Stakeholder Analysis

| Stakeholder | Interest / need | Expected interaction | Priority |
|---|---|---|---|
| Demonstration user / analyst | Submit an example customer record and understand the model output | Uses the web form and reads the result | High |
| Lecturer / DEPI evaluator | Verify project objectives, technical correctness, evidence, and team contributions | Reviews report, diagrams, test evidence, GitHub repository, and live demo | High |
| Data Engineering member | Maintain data quality and consistent input schema | Supplies cleaned data and validation artifacts | High |
| Machine Learning member | Train, evaluate, and package a model with compatible preprocessing | Supplies model artifact, metrics, and inference requirements | High |
| AWS & MLOps member | Maintain cloud infrastructure and MLOps-related configuration | Supports image/compute/monitoring integration | High |
| Deployment & Monitoring member | Make the service reachable, observable, and maintainable | Maintains API integration, Docker deployment, Nginx/HTTPS, and CloudWatch configuration | High |
| Telecom retention team (future stakeholder) | Identify customers for further review and plan retention action | Would consume ranked/flagged customers after business integration | Medium / future scope |
| Customers (indirect stakeholders) | Fair, secure, and responsible handling of their information | Not direct users of this academic prototype | Medium |

## Stakeholder constraints

- The current demonstration uses a public sample dataset and manually entered example values.
- No live customer system or retention platform is integrated.
- The current public demo does not have recorded authentication or rate limiting.
- Predictions are decision-support outputs only and should not be treated as a definitive statement about a customer.
