# Version Control and Collaboration

## 1. Repository

GitHub repository: https://github.com/nhahub/NHA-5-164

## 2. Branching approach

The project used a lightweight feature-branch approach for individual work. A deployment/monitoring branch named `ammar-deployment-monitoring` was recorded. This is not evidence of a fully formal GitFlow process.

Recommended collaboration workflow:

1. Keep the shared integration branch stable.
2. Create a focused branch for each feature or documentation package.
3. Commit small, logically related changes with descriptive messages.
4. Review changes before merging into the shared branch.
5. Test integrated changes and record the commit hash in the release/test record.

## 3. Recorded commit example

A commit recorded in the project history was:

- Commit: `e077563`
- Message: `Add customer churn ML pipeline and deployment artifacts`

The verified delivery history contains `e077563`, `bd1662c` and `58bbea1`, all uploaded by the team leader. The default branch is `ammar-deployment-monitoring`. Preserve authentic individual contribution records; do not fabricate commits or authorship.

## 4. Commit message conventions

Examples:

- `docs: add project planning and requirements`
- `docs: add architecture and deployment diagrams`
- `feat(api): validate prediction request schema`
- `fix(ui): handle API error response`
- `test(api): add prediction endpoint tests`

## 5. CI/CD status

Repository CI is defined in `.github/workflows/ci.yml` for automated tests and Docker validation. A successful GitHub Actions run remains to be verified. Deployment to AWS is manual; no automatic cloud release is claimed.

## 6. Collaboration evidence to include

- Branch list and commit history screenshots or links.
- Pull request links, if used.
- Contributors and their delivered files.
- Test evidence for integrated changes.

Never include AWS credentials, access keys, private tokens, or secrets in repository history.
