# Bug and Issue Reports

## Known resolved issue

| ID | Summary | Impact | Resolution | Status |
|---|---|---|---|---|
| BUG-01 | Frontend HTML file contained unintended pasted content, preventing the page from rendering correctly. | Frontend page was malformed during deployment. | The clean HTML content was extracted/reinstalled and Nginx was reloaded; the user then confirmed the interface and prediction flow worked. | Resolved |

## Open verification items (not confirmed defects)

| ID | Item | Why it matters | Next action | Status |
|---|---|---|---|---|
| VER-01 | Confirm EC2 security group does not expose TCP 8000 publicly. | API should be reached through Nginx rather than directly from the internet. | Inspect inbound rules and record a redacted screenshot. | To verify |
| VER-02 | Confirm exact prediction route and schema in OpenAPI. | Prevents API documentation from inventing endpoint details. | Copy method/path/request/response schema from live API docs or source. | To verify |
| VER-03 | Execute invalid-input and error-path tests. | Confirms validation and error handling. | Run test cases in a safe environment and attach results. | To verify |
| VER-04 | Confirm duplicate-row treatment in final cleaning code. | Ensures data-quality report matches actual processing. | Inspect final notebook/script and update data documentation. | To verify |
| VER-05 | Test notification requirements for CloudWatch alarms. | Alarm state changes do not imply email/SMS notification. | Add SNS only if required, then test delivery. | Not implemented / optional |

## Issue reporting template

- **Issue ID:**
- **Date discovered:**
- **Environment / image tag:**
- **Steps to reproduce:**
- **Expected result:**
- **Actual result:**
- **Severity:**
- **Root cause:**
- **Fix / workaround:**
- **Retest evidence:**
- **Status / owner:**

## Follow-up — 8 December 2026

VER-02: health and prediction routes verified locally and over public HTTPS; exact live OpenAPI exposure still unverified.
VER-03: missing fields, invalid categories, empty requests and malformed JSON passed local FastAPI integration tests.
VER-04: final validation rejects duplicate IDs and full raw duplicate rows before removing `customerID`; no silent row removal is implemented.
VER-01 and VER-05 remain open.
