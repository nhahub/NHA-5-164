# Telco Customer Churn Dataset

## 1. Dataset Overview

This project uses the IBM Telco Customer Churn dataset to build a machine learning pipeline for predicting customer churn.

- Total records: 7,043
- Original columns: 21
- Target variable: Churn
- Identifier column: customerID
- Churn rate: Approximately 26.54%

## 2. Data Source

- Dataset: IBM Telco Customer Churn
- Original file: data/raw/telco_churn.csv

## 3. Dataset Columns

The original dataset contains 21 columns:

| Column | Description |
|---|---|
| customerID | Unique customer identifier |
| gender | Customer gender |
| SeniorCitizen | Whether the customer is a senior citizen |
| Partner | Whether the customer has a partner |
| Dependents | Whether the customer has dependents |
| tenure | Number of months the customer has stayed |
| PhoneService | Whether phone service is subscribed |
| MultipleLines | Whether multiple phone lines are subscribed |
| InternetService | Type of internet service |
| OnlineSecurity | Whether online security is subscribed |
| OnlineBackup | Whether online backup is subscribed |
| DeviceProtection | Whether device protection is subscribed |
| TechSupport | Whether technical support is subscribed |
| StreamingTV | Whether streaming TV is subscribed |
| StreamingMovies | Whether streaming movies are subscribed |
| Contract | Customer contract type |
| PaperlessBilling | Whether paperless billing is enabled |
| PaymentMethod | Customer payment method |
| MonthlyCharges | Monthly amount charged |
| TotalCharges | Total amount charged |
| Churn | Whether the customer left the company |

## 4. Data Cleaning

The following cleaning steps are applied:

- Check for duplicate customer records.
- Convert TotalCharges from string to numeric.
- Replace 11 whitespace-only TotalCharges values with 0.0 because those records have tenure = 0.
- Validate numeric and categorical columns.
- Validate allowed categorical values.
- Encode the target variable: No = 0 and Yes = 1.
- Remove customerID from model features.

## 5. Data Preprocessing

The preprocessing pipeline uses scikit-learn.

### Numerical Features
- Median imputation.
- StandardScaler for feature scaling.

### Categorical Features
- Most frequent value imputation.
- OneHotEncoder for categorical encoding.
- Unknown categories handled using handle_unknown="ignore".

The preprocessing transformer must be fitted only on training data to prevent data leakage.

## 6. Dataset Splitting

The cleaned dataset is split using stratified sampling:

| Dataset | Percentage |
|---|---:|
| Training | 70% |
| Validation | 15% |
| Testing | 15% |

Generated files:

- data/processed/train.csv
- data/processed/val.csv
- data/processed/test.csv

## 7. Validation Results

| Dataset | Rows | Churn Rate | Missing Values |
|---|---:|---:|---:|
| Train | 4,930 | 26.53% | 0 |
| Validation | 1,056 | 26.52% | 0 |
| Test | 1,057 | 26.58% | 0 |

## 8. Related Files

- configs/schema.json: Dataset schema and validation rules.
- src/data/validate.py: Data validation and cleaning.
- src/data/preprocess.py: Preprocessing and dataset splitting.
- tests/test_data.py: Automated data pipeline tests.
