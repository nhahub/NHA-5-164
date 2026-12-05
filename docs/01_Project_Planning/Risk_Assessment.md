# Risk Assessment and Mitigation Plan

| ID | Risk | Likelihood | Impact | Mitigation / response | Current status |
|---|---|---|---|---|---|
| R1 | Class imbalance causes misleading accuracy | High | High | Report precision, recall, F1, ROC-AUC, and average precision; inspect confusion matrix; document threshold choice | Addressed in reported evaluation; business-cost validation remains open |
| R2 | Dataset is small or not representative of a live telecom population | High | High | Describe it as a sample dataset; avoid claims of production generalization; validate on newer provider data before deployment use | Accepted limitation |
| R3 | Data schema mismatch between training and API | Medium | High | Keep a canonical feature list; validate request payloads; add regression tests against the model pipeline | To verify with final API tests |
| R4 | Model artifact unavailable or incompatible in container | Medium | High | Package/version the artifact with the application; test container startup and prediction after each image build | Verify every release |
| R5 | EC2 or container stops unexpectedly | Medium | High | Use EC2 status checks, Docker restart policy, CloudWatch dashboard/alarms, and a documented restart procedure | Monitoring configured; recovery drill not recorded |
| R6 | Unexpected AWS charges | Medium | Medium | Monitor Billing/Cost Explorer, stop or terminate resources when no longer needed, review EBS/IP/ECR/CloudWatch costs | Ongoing operational task |
| R7 | Public endpoint is abused or receives sensitive data | Medium | High | Use demo/synthetic records only; restrict access where possible; add authentication and rate limiting before production | Open limitation: no recorded authentication/rate limiting |
| R8 | API port is directly exposed | Medium | High | Keep API port 8000 bound/restricted to the host/reverse proxy; allow only required public web ports in the EC2 security group | **To verify** in the live security group |
| R9 | HTTPS certificate renewal fails | Low/Medium | High | Keep Certbot renewal configuration and test renewal periodically; monitor expiry | Auto-renewal configured; periodic renewal test still required |
| R10 | Logs expire before an incident is investigated | Medium | Medium | Current retention is 7 days; export/archive logs if a longer audit window is required | 7-day retention configured |
| R11 | CloudWatch alarm fires but nobody receives notification | Medium | Medium | Add an SNS topic/subscription and test notifications if alerting is required | No SNS email/SMS notifications recorded |
| R12 | Model drift or changing customer behavior reduces quality | Medium | High | Capture appropriately governed feedback labels; schedule evaluation/retraining; define drift indicators | Not implemented in current scope |
| R13 | Team integration delays final release | Medium | Medium | Agree interface contracts early; use feature branches and integration checkpoints; track blockers | Managed through team coordination |

## Risk review cadence

Review risks at each integration milestone and before the final demonstration. Record newly discovered issues, their owner, due date, and resolution evidence.
