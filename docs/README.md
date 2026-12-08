# Customer Churn Prediction & MLOps on AWS - DEPI Submission Documentation

**Documentation package version:** 3.3
**Prepared:** 8 December 2026
**Project:** Customer Churn Prediction & MLOps on AWS
**Scholarship repository (confirmed by the team leader):** https://github.com/nhahub/NHA-5-164
**Live demonstration:** https://customer-churn-demo.duckdns.org

## Why this package exists

This documentation package has been aligned with the files supplied from the DEPI SharePoint folder, including the updated Project Documentation Guidelines, the official Project Proposal Template, the DEPI lifecycle roadmap image, the DEPI trainee instructions, and the separate 9-page Infographic Template Guide.

It covers the written project documentation from planning through design, implementation, testing, and final reporting. It is not a replacement for the source-code repository, the actual presentation slide deck, or the finished infographic image.

## Required final handover groups

1. **Project source code** - the complete working team source repository at the confirmed scholarship repository.
2. **Project presentation** - actual final PPT/PDF. The `Presentation_Outline.md` is only an outline.
3. **Project infographic** - exactly one landscape 16:9 slide image, minimum 1920 x 1080, following `07_Final_Delivery/Infographic_Compliance_Checklist.md`.
4. **Project documentation** - this `docs/` folder, including the filled official proposal form.

The team leader confirms that the final presentation and infographic are completed and comply with the supplied DEPI specifications. The actual [presentation](../presentation/Customer_Churn_MLOps_Presentation.pptx) and [infographic](../infographic/Customer_Churn_MLOps_Infographic.jpeg) were uploaded in commit `58bbea1`; independent visual verification remains pending.

## Document map

| Folder / file | Contents |
|---|---|
| `00_DEPI_Submission_Mapping.md` | Crosswalk from official DEPI requirements to the documents and evidence. |
| `01_Project_Planning/` | Filled Project Proposal (DOCX and Markdown), plan, timeline, roles, risks, KPIs, and team contribution record. |
| `02_Literature_Review/` | Research review, model card, and lecturer-feedback / grading-rubric record. |
| `03_Requirements/` | Stakeholders, user stories, use cases, functional and non-functional requirements. |
| `04_System_Design/` | Architecture, data model, API, UI/UX, and Mermaid diagrams. |
| `05_Implementation/` | Coding standards, version control, source audit, deployment/monitoring record, and frontend-source handover gap. |
| `06_Testing/` | Test plan, test cases, and bug/verification reports. |
| `07_Final_Delivery/` | User manual, final report, presentation outline, infographic checklist, sign-off checklist. |

## Known implementation facts

- Dataset: IBM Telco Customer Churn sample; 7,043 raw rows and 21 raw columns. The model uses 19 predictors and the `Churn` target after excluding `customerID`.
- Selected model: Random Forest pipeline; recorded decision threshold `0.3290680662655575`.
- Recorded evaluation: accuracy 77.483%, precision 56.232%, recall 69.039%, F1 61.981%, ROC-AUC 84.069%, average precision 67.087%.
- Recorded confusion matrix: `[[625, 151], [87, 194]]` (rows = actual No Churn/Churn; columns = predicted No Churn/Churn).
- The output score is not established as a calibrated probability.
- Hosting and serving: FastAPI, Docker, Amazon ECR, Amazon EC2, Nginx, DuckDNS, and Let's Encrypt HTTPS.
- Monitoring: CloudWatch Log Group `/customer-churn/api`, 7-day retention, metric filters, dashboard, and alarms.
- The application does not use a separate relational or NoSQL customer database.

## Important boundaries and facts to preserve

- The data is a public/sample dataset, not a live telecom provider database.
- Earlier EDA reported 22 duplicate-like rows. Final validation rejects duplicate customer IDs and full raw duplicates before removing `customerID`; it does not silently delete rows.
- Repository CI is defined for tests and Docker validation; GitHub run results remain pending and AWS deployment is manual. Customer authentication, rate limiting, autoscaling, automated retraining and SNS delivery are not recorded as implemented.
- Latency/uptime values in the KPI document are proposed targets unless supported by measurement logs.
- The 7-day retention setting applies to CloudWatch logs, not to website runtime.
- The public demo should be used with synthetic/sample input only.

## DEPI-specific items still requiring confirmation

1. **GitHub repository:** the team leader confirms that `nhahub/NHA-5-164` is the repository assigned for this scholarship project. Use this repository as the submission destination.
2. **Presentation and infographic:** both actual assets are uploaded and linked; compliance is team-confirmed, not independently visually audited.
3. **Lecturer feedback and grade rubric:** add actual feedback and official grading weights only when received.
4. **Test evidence:** execute outstanding test cases and attach dated, sanitized results.

## Repository upload

The documentation and final assets are already uploaded in `58bbea1`. See the root README, [evidence record](../evidence/README.md) and [final checklist](07_Final_Delivery/Final_Submission_Checklist.md) for validation and remaining sign-off items. Never upload AWS credentials, private keys, `.env` files, access tokens, or real customer personal data.
