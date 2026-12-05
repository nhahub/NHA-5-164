# Model Card - Customer Churn Random Forest

## Intended use

Academic demonstration of binary customer churn classification using the IBM Telco Customer Churn sample dataset. The model is intended for educational evaluation and synthetic-record demos, not autonomous retention decisions or production customer-risk scoring.

## Model identity

- Model: scikit-learn Random Forest pipeline, serialized with Joblib.
- Artifact: `models/churn_pipeline.joblib`.
- Selected model: `random_forest`.
- Decision threshold: `0.3290680662655575`.
- Input schema: 19 features in `models/input_contract.json`; target is `Churn`.

## Dataset

The raw sample has 7,043 records and 21 columns. `customerID` is an identifier and excluded from model input. The modeling input has 19 predictors; the target is separate. The target distribution in the project record is 5,174 No Churn and 1,869 Churn records.

## Reported evaluation

| Metric | Project-reported result |
|---|---:|
| Accuracy | 77.483% |
| Precision | 56.232% |
| Recall | 69.039% |
| F1-score | 61.981% |
| ROC-AUC | 84.069% |
| Average Precision | 67.087% |

Confusion matrix (actual rows / predicted columns): `[[625, 151], [87, 194]]`.

The team notes that Gradient Boosting had a higher Average Precision in the full candidate comparison but was not eligible under the final selection rule; Random Forest was selected from the eligible set. Refer to `models/cv_comparison.csv` and `models/metrics.json` for the underlying selection/evaluation record.

## Limitations and cautions

- Earlier project iterations inspected the test set and performed EDA on the full dataset before splitting. Treat the recorded test metrics as project-reported results, not untouched external validation.
- The returned `churn_probability` is a model score for class `Churn=1`; probability calibration has not been demonstrated.
- No business-cost analysis has been completed to select a threshold based on the cost of false positives and false negatives.
- No independent fairness audit, subgroup performance review, or future-period validation is recorded.
- The sample dataset does not represent live customer records or guarantee performance on a different population.
- Model artifacts are pickle-based. Load only trusted files with matching metrics, contract, and checksum and compatible pinned library versions.
