# Customer Churn Prediction & MLOps on AWS - DEPI Submission Documentation

**Documentation package version:** 3.1  
**Prepared:** 5 December 2026  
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

The team leader confirms that the final presentation and infographic are already completed and comply with the supplied DEPI specifications. Their actual files were not attached to this ChatGPT working session, so they cannot be copied into this upload bundle; ensure the team’s final PPT/PDF and infographic image are present in the confirmed scholarship repository and link them from the root README.

## Document map

| Folder / file | Contents |
|---|---|
| `00_DEPI_Submission_Mapping.md` | Crosswalk from official DEPI requirements to the documents and evidence. |
| `01_Project_Planning/` | Filled Project Proposal (DOCX and Markdown), plan, timeline, roles, risks, KPIs. |
| `02_Literature_Review/` | Research review and lecturer-feedback / grading-rubric record. |
| `03_Requirements/` | Stakeholders, user stories, use cases, functional and non-functional requirements. |
| `04_System_Design/` | Architecture, data model, API, UI/UX, and Mermaid diagrams. |
| `05_Implementation/` | Coding standards, version control, deployment and execution. |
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
- The 22 duplicate rows were detected during inspection; the exact treatment must be checked in the final cleaning code before writing that they were removed.
- No formal CI/CD pipeline, customer authentication, rate limiting, autoscaling, automated model retraining, or SNS email/SMS alert delivery is recorded as implemented.
- Latency/uptime values in the KPI document are proposed targets unless supported by measurement logs.
- The 7-day retention setting applies to CloudWatch logs, not to website runtime.
- The public demo should be used with synthetic/sample input only.

## DEPI-specific items still requiring confirmation

1. **GitHub repository:** the team leader confirms that `nhahub/NHA-5-164` is the repository assigned for this scholarship project. Use this repository as the submission destination.
2. **Presentation and infographic upload:** the team confirms both assets are complete and compliant; add the actual PPT/PDF and single-slide image to the approved repository and link them from the root README.
3. **Lecturer feedback and grade rubric:** add actual feedback and official grading weights only when received.
4. **Test evidence:** execute outstanding test cases and attach dated, sanitized results.

## Repository upload

Copy this `docs/` folder into the confirmed scholarship repository. Add links to `docs/README.md`, the actual presentation file, and the actual infographic image in the repository root `README.md`. Commit with a descriptive message and record the final branch and commit hash. Never upload AWS credentials, private keys, `.env` files, access tokens, or real customer personal data.
