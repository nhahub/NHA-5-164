# Source Code Audit and Repository Integration Notes

**Audit date:** 5 December 2026  
**Audit basis:** the clean `Customer_Churn_Final_Project.zip` handoff created on 4 December 2026, the scholarship repository baseline through documentation commit `bd1662c`, and the recorded live deployment facts.

## Findings

1. At the start of this audit, the scholarship repository had the original data/EDA/model contribution and the documentation commit `bd1662c`. The initial source commit `e077563` contained 26 files focused on data, notebooks, validation/preprocessing, and the `abdalmoneim_ml` contribution. The later clean source handoff supplied additional serving and deployment files that were not yet present in that baseline.
2. The source-integration bundle is prepared to add the reviewed FastAPI service (`api/app.py`), Docker build, pinned API requirements, model artifact plus matching metrics and input contract, prediction/training/evaluation modules, processed data splits, deployment helpers, CloudWatch templates, IAM templates, Nginx reference config, and tests. Existing team files under `data/`, `notebooks/`, `src/data/`, `configs/schema.json`, and `tests/test_data.py` are preserved; conflicting files are skipped rather than overwritten.
3. The clean handoff archive does not include the deployed static frontend HTML/CSS/JavaScript files or the exact live Nginx site configuration. The live site has been deployed and confirmed working by the team, but the actual frontend source should be added from the team's local dashboard/frontend files or recovered from the EC2 web root before claiming that the entire website is reproducible from GitHub. The checked-in Nginx file is a reference template, not proof that it is identical to the active server block.
4. `configs/aws_config.yaml` in the original handoff contained a literal AWS account ID and bucket name. The repository overlay replaces them with `__AWS_ACCOUNT_ID__` and `__S3_BUCKET_NAME__` placeholders. No access keys or private keys were found in the inspected source handoff. Do not add credentials or live account identifiers.
5. The older handoff README/deployment notes describe direct HTTP access to port 8000. The final deployed site is accessed through HTTPS on the DuckDNS hostname, with Nginx serving the frontend and proxying `/api/` to FastAPI on `127.0.0.1:8000`. Keep inbound port 8000 closed to public traffic and verify the active EC2 security group before sign-off. The reusable EC2 template binds the container port to localhost.
6. The source archive has no GitHub Actions workflow or other CI/CD definition. Do not claim that automated CI/CD has been implemented. A SageMaker pipeline definition is present as source, but the verified live inference deployment is FastAPI on EC2; do not claim a SageMaker real-time endpoint is deployed.

## Static validation

- SHA-256 entries in the clean source archive were checked successfully for all listed files.
- Python syntax parsing for the included API, source, pipeline, and helper modules completed successfully.
- JSON and YAML files in the source overlay parsed successfully.
- The packaged model's SHA-256 matches the `model_sha256` value in `models/metrics.json`.
- The documentation manifest hashes and file count were regenerated and verified.
- A text-file scan of the overlay found no known AWS account IDs, access-key patterns, private-key headers, or hard-coded `aws_secret_access_key` assignments.
- The audit container ran **28 tests successfully and 5 failed**. The failures were package/artifact compatibility failures: the audit container had NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0, scikit-learn 1.8.0, joblib 1.5.3, and threadpoolctl 3.6.0, while the project pins NumPy 2.2.6, pandas 2.3.3, SciPy 1.15.3, scikit-learn 1.7.2, joblib 1.6.0, and threadpoolctl 3.8.0. Four model tests could not load the fitted artifact under the different scikit-learn version, and one environment test correctly detected version drift. This is not evidence of failure in the deployed Docker runtime; rerun the tests in a fresh environment with the exact pinned dependencies or inside the built Docker image before final sign-off.

## Remaining repository completion steps

- Run `MERGE_SOURCE_TO_GITHUB.ps1` from the source-integration bundle and verify the resulting GitHub commit.
- Review any local `dashboard/` or `frontend/` files reported by the script. Add the actual deployed HTML/CSS/JavaScript source if available.
- Reconcile the Nginx reference template with the active EC2 configuration before reuse.
- Run tests with the pinned package versions and save dated evidence.
- Add the actual team-approved presentation and infographic as the final two repository assets.

## Follow-up verification — 8 December 2026

The original audit above records the pre-integration handoff and historical environment mismatch. Commit `58bbea1` subsequently included the integrated source, frontend, dashboard, final PPTX and JPEG infographic.

A fresh Python 3.13.17 Windows environment with pinned requirements passed all 31 original repository tests. Seven new FastAPI integration tests were added; the full suite then passed 38/38 in 3.16 seconds (two dependency deprecation warnings, no failures). Local Docker build (cached layers) and local health/prediction smoke checks succeeded. Public HTTPS API checks returned the same synthetic prediction. See [evidence](../../evidence/README.md).

CI is defined but its GitHub execution remains pending verification. Exact AWS network configuration and monitoring evidence remain pending. The historical mismatched-environment test count is not directly comparable with the current repository suite.
