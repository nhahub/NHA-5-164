# Data Model and Schema

## 1. Data source

The project uses the IBM Telco Customer Churn sample dataset distributed via the Kaggle listing. The raw dataset contains 7,043 rows and 21 columns. Each row represents one customer record; `Churn` is the binary target. The identifier `customerID` is removed from the modeling input.

## 2. Modeling schema

After excluding `customerID`, the recorded prepared table has 20 columns: 19 predictors and the target `Churn`.

### Numeric predictors

| Column | Meaning |
|---|---|
| `SeniorCitizen` | Binary senior-citizen indicator (0/1) |
| `tenure` | Customer tenure in months |
| `MonthlyCharges` | Current monthly charge |
| `TotalCharges` | Total charges to date; converted to numeric during preparation |

### Categorical predictors

`gender`, `Partner`, `Dependents`, `PhoneService`, `MultipleLines`, `InternetService`, `OnlineSecurity`, `OnlineBackup`, `DeviceProtection`, `TechSupport`, `StreamingTV`, `StreamingMovies`, `Contract`, `PaperlessBilling`, and `PaymentMethod`.

### Target

| Column | Meaning |
|---|---|
| `Churn` | Binary outcome indicating whether the customer churned (1) or did not churn (0) in the project's encoded data |

## 3. Data preparation notes

- `customerID` is removed because it is an identifier, not a predictive customer attribute.
- `TotalCharges` is converted to a numeric type.
- The prepared table was reported as having no remaining missing values.
- A duplicate check reported 22 duplicate rows. **The exact handling of these rows must be verified in the final cleaning script/notebook.** Do not state that they were removed unless the code confirms this.
- The recorded target counts are 5,174 non-churn records and 1,869 churn records (approximately 26.54% churn).

## 4. Logical and physical data model

The current application does **not** use a relational or NoSQL customer database. The logical unit is a row in a tabular CSV/model input schema. The trained pipeline is stored as a serialized model artifact (joblib file). Application logs are stored separately in CloudWatch.

Therefore, a conventional ER diagram with database tables, foreign keys, and relational normalization is **not applicable** to the current implementation. The dataset schema and processing flow are the appropriate data-model artifacts for this project.

## 5. Data dictionary and schema governance

The API's exact field types, allowed values, required/optional status, and validation limits must match the FastAPI request model and the trained pipeline. Before final submission, compare this list with the deployed API's OpenAPI schema and the preprocessing pipeline's expected feature list.
