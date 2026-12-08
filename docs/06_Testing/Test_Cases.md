# Test Cases

**Result key:** `Verified in prior demo` means the project owner previously confirmed this behavior in conversation; it is not a substitute for a dated test log for the final assessment. `Not yet evidenced` means the test must be executed and recorded.

| ID | Test scenario | Steps / input | Expected result | Current evidence status |
|---|---|---|---|---|
| TC-01 | Open public website | Browse to the HTTPS hostname | Frontend loads without browser TLS warning | Verified in prior demo; capture dated screenshot |
| TC-02 | API health | Send `GET /api/health` | JSON indicates `status=healthy`, selected model `random_forest`, and threshold | Verified in prior demo |
| TC-03 | Valid prediction from UI | Submit a complete synthetic customer record | UI displays class and model score | Verified in prior demo; capture sanitized request/result |
| TC-04 | Valid prediction via direct API | Use exact route/schema from OpenAPI | API returns documented response | Not yet evidenced in this package |
| TC-05 | Missing required field | Omit one required input | API returns a controlled validation error | Not yet evidenced |
| TC-06 | Invalid categorical value | Submit a value outside the supported schema | Request is rejected or safely handled | Not yet evidenced |
| TC-07 | Malformed JSON | Send malformed JSON to prediction route | Controlled 4xx response; service remains healthy | Not yet evidenced |
| TC-08 | Model loading failure | Test in a safe non-production test environment without the artifact | Service fails safely and logs diagnostic information | Not yet evidenced; do not disrupt public demo |
| TC-09 | HTTPS certificate | Inspect browser certificate and TLS connection | Valid certificate for public hostname | Verified in prior demo; retain screenshot/cert evidence |
| TC-10 | API port exposure | Inspect EC2 security-group inbound rules | Port 8000 is not publicly open; public access uses intended web ports | To verify |
| TC-11 | CloudWatch log ingestion | Submit test request, inspect `/customer-churn/api` | New request event appears | Monitoring configured; capture current log evidence |
| TC-12 | Request metric filter | Generate a request and inspect `RequestCount` | Metric increments when expected log event is emitted | Configured; verify with live data |
| TC-13 | Server-error metric/alarm | In a controlled test environment generate a test 5xx event | `ServerErrors` metric/alarm behaves as configured | Not yet evidenced; do not intentionally break production demo |
| TC-14 | CPU alarm | Review alarm configuration and, if safe, test in a controlled manner | Alarm threshold matches documented setting | Configuration recorded; alarm firing not evidenced |
| TC-15 | Responsive UI | Test desktop and narrow-screen viewport | Inputs/results remain usable | Not yet evidenced |
| TC-16 | User acceptance | Ask evaluator/user to complete a synthetic prediction | User completes task and understands score limitation | Not yet evidenced |

## Test execution record template

| Test ID | Date/time | Tester | Build/image tag | Result (Pass/Fail/Blocked) | Evidence link | Issue ID / notes |
|---|---|---|---|---|---|---|
| | | | | | | |

## Verified execution update — 8 December 2026

| Test | Environment | Result | Evidence |
|---|---|---|---|
| TC-02 | Public HTTPS API | Pass | [Verification record](../../evidence/README.md) |
| TC-04 | Public HTTPS API and local Docker | Pass | Same reference synthetic prediction |
| TC-05 | Local FastAPI TestClient | Pass | [JUnit report](../../evidence/test-results.xml) |
| TC-06 | Local FastAPI TestClient | Pass | JUnit report |
| TC-07 | Local FastAPI TestClient | Pass | JUnit report |
| Automated suite | Windows, Python 3.13.17 | 38 passed, 0 failed | JUnit report |

Tester: Ammar (team leader). Baseline source commit: `58bbea1` plus seven locally added API tests. This record does not establish a new browser UI test, live AWS security-group check, or CloudWatch alarm test.
