# Final verification record

Date: 8 December 2026 (Egypt local time). Tester: Ammar, project team leader. Based on the actual PowerShell results provided during the final review.

| Check | Observed result |
|---|---|
| Fresh Python environment | Python 3.13.17, pinned dependencies installed |
| Original repository tests | 31 passed in 15.29 s |
| Full suite including 7 new API tests | 38 passed, 0 failed, 2 warnings in 3.16 s |
| Local Docker build | Successful; cached layers used |
| Local container health | Healthy, random_forest |
| Local container prediction | HTTP 200, score 0.20670137979021821, class 0 |
| Public HTTPS health | Healthy, random_forest |
| Public HTTPS prediction | Same score and class as local container |
| Decision threshold | 0.3290680662655575 |

The two warnings concern upstream OpenTelemetry and Starlette deprecations; they did not cause failures. Local Docker logs confirmed successful model loading and HTTP 200 for health and predict.

[Actual JUnit report](test-results.xml) (machine hostname omitted for privacy). The score is not established as a calibrated real-world probability. These tests do not establish current AWS monitoring or security configuration.

## Remaining evidence

Capture genuine, redacted screenshots of EC2 state, ECR image tag, security-group rules, CloudWatch dashboard/logs/alarms, HTTPS browser UI, synthetic result and mobile UI. Record SageMaker execution only if actually run. Do not include secrets, IPs, account identifiers or real customer data.

Verify the repository Actions run after push. Record actual lecturer feedback and official grading weights when received. Do not fabricate evidence, screenshots or successful test results.
