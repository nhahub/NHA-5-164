
"""Data validation and preprocessing for the IBM Telco Customer Churn dataset."""

from pathlib import Path

import numpy as np
import pandas as pd


# ---------------------------------------------------------------------
# Dataset configuration
# ---------------------------------------------------------------------

ID_COL = "customerID"
TARGET_COL = "Churn"

NUMERIC_COLS = [
    "SeniorCitizen",
    "tenure",
    "MonthlyCharges",
    "TotalCharges",
]

CATEGORICAL_COLS = [
    "gender",
    "Partner",
    "Dependents",
    "PhoneService",
    "MultipleLines",
    "InternetService",
    "OnlineSecurity",
    "OnlineBackup",
    "DeviceProtection",
    "TechSupport",
    "StreamingTV",
    "StreamingMovies",
    "Contract",
    "PaperlessBilling",
    "PaymentMethod",
]

# Backward-compatible names used by other project modules.
EXPECTED_NUMERIC_COLS = NUMERIC_COLS
EXPECTED_CATEGORICAL_COLS = CATEGORICAL_COLS

REQUIRED_COLS = [
    ID_COL,
    *EXPECTED_NUMERIC_COLS,
    *EXPECTED_CATEGORICAL_COLS,
    TARGET_COL,
]

# Expected categories in the original IBM Telco dataset.
ALLOWED_CATEGORIES = {
    "gender": {"Male", "Female"},
    "Partner": {"Yes", "No"},
    "Dependents": {"Yes", "No"},
    "PhoneService": {"Yes", "No"},
    "MultipleLines": {"Yes", "No", "No phone service"},
    "InternetService": {"DSL", "Fiber optic", "No"},
    "OnlineSecurity": {"Yes", "No", "No internet service"},
    "OnlineBackup": {"Yes", "No", "No internet service"},
    "DeviceProtection": {"Yes", "No", "No internet service"},
    "TechSupport": {"Yes", "No", "No internet service"},
    "StreamingTV": {"Yes", "No", "No internet service"},
    "StreamingMovies": {"Yes", "No", "No internet service"},
    "Contract": {"Month-to-month", "One year", "Two year"},
    "PaperlessBilling": {"Yes", "No"},
    "PaymentMethod": {
        "Electronic check",
        "Mailed check",
        "Bank transfer (automatic)",
        "Credit card (automatic)",
    },
}


# ---------------------------------------------------------------------
# Validation helpers
# ---------------------------------------------------------------------

def validate_schema(df: pd.DataFrame) -> None:
    """Ensure that all required columns are present and uniquely named."""

    if not df.columns.is_unique:
        raise ValueError("Duplicate column names found in the dataset.")

    missing_cols = set(REQUIRED_COLS) - set(df.columns)

    if missing_cols:
        raise ValueError(
            f"Missing required columns: {sorted(missing_cols)}"
        )


def validate_unique_records(df: pd.DataFrame) -> None:
    """Check that customer IDs and complete records are unique."""

    if df[ID_COL].duplicated().any():
        raise ValueError("Duplicate customerID values found.")

    if df.duplicated().any():
        raise ValueError("Duplicate rows found in the dataset.")


def clean_total_charges(df: pd.DataFrame) -> None:
    """
    Convert TotalCharges to numeric.

    Blank values are accepted only when tenure = 0, because these
    customers have no accumulated charges.
    """

    raw_values = df["TotalCharges"].astype("string").str.strip()
    blank_mask = raw_values.isna() | raw_values.eq("")

    # Convert valid numeric values while preserving blank entries.
    converted = pd.to_numeric(
        raw_values.mask(blank_mask),
        errors="coerce",
    )

    # Do not silently treat invalid text as missing data.
    invalid_mask = converted.isna() & ~blank_mask

    if invalid_mask.any():
        raise ValueError("Invalid text values found in TotalCharges.")

    # Blank charges are valid only for customers with zero tenure.
    if (blank_mask & df["tenure"].ne(0)).any():
        raise ValueError(
            "Blank TotalCharges found for customers with tenure > 0."
        )

    df["TotalCharges"] = converted.fillna(0.0).astype(float)


def validate_numeric_columns(df: pd.DataFrame) -> None:
    """Validate numeric fields, their types, and expected ranges."""

    for col in EXPECTED_NUMERIC_COLS:
        df[col] = pd.to_numeric(df[col], errors="coerce")

        if df[col].isna().any():
            raise ValueError(
                f"Missing or non-numeric values found in '{col}'."
            )

        if not np.isfinite(df[col]).all():
            raise ValueError(f"Non-finite values found in '{col}'.")

    if not df["SeniorCitizen"].isin([0, 1]).all():
        raise ValueError("SeniorCitizen must contain only 0 or 1.")

    # The upper limit reflects the current IBM Telco dataset.
    if not df["tenure"].between(0, 72).all():
        raise ValueError("Tenure values must be between 0 and 72.")

    if (df["MonthlyCharges"] < 0).any():
        raise ValueError("MonthlyCharges cannot be negative.")

    if (df["TotalCharges"] < 0).any():
        raise ValueError("TotalCharges cannot be negative.")


def validate_categorical_columns(df: pd.DataFrame) -> None:
    """Check categorical fields against their expected values."""

    for col, allowed_values in ALLOWED_CATEGORIES.items():
        if df[col].isna().any():
            raise ValueError(
                f"Missing values found in categorical column '{col}'."
            )

        actual_values = set(df[col].unique())
        unexpected_values = actual_values - allowed_values

        if unexpected_values:
            raise ValueError(
                f"Unexpected values in '{col}': "
                f"{sorted(unexpected_values)}"
            )


def encode_target(df: pd.DataFrame) -> None:
    """Encode churn labels: Yes -> 1 and No -> 0."""

    target_mapping = {"No": 0, "Yes": 1}

    if df[TARGET_COL].isna().any():
        raise ValueError("Missing values found in the target column.")

    unexpected_values = set(df[TARGET_COL].unique()) - set(target_mapping)

    if unexpected_values:
        raise ValueError(
            f"Unexpected target values: {sorted(unexpected_values)}"
        )

    df[TARGET_COL] = df[TARGET_COL].map(target_mapping).astype(int)


# ---------------------------------------------------------------------
# Main data loading and preprocessing function
# ---------------------------------------------------------------------

def load_and_clean_raw_data(csv_path: str | Path) -> pd.DataFrame:
    """
    Load, validate, and preprocess the raw Telco Churn dataset.

    Returns:
        A cleaned DataFrame with an encoded target and without customerID.
    """

    path = Path(csv_path)

    if not path.is_file():
        raise FileNotFoundError(f"Dataset file not found: {path}")

    df = pd.read_csv(path)

    # Check the dataset structure before processing its contents.
    validate_schema(df)

    # Detect integrity issues instead of silently deleting records.
    validate_unique_records(df)

    # Convert tenure first because it is needed for TotalCharges cleaning.
    df["tenure"] = pd.to_numeric(df["tenure"], errors="coerce")

    if df["tenure"].isna().any():
        raise ValueError("Invalid or missing values found in tenure.")

    clean_total_charges(df)

    # Validate the remaining numeric and categorical fields.
    validate_numeric_columns(df)
    validate_categorical_columns(df)

    # Convert the target into a binary label for machine learning.
    encode_target(df)

    # customerID is an identifier, not a predictive feature.
    df = df.drop(columns=[ID_COL])

    return df.reset_index(drop=True)


# ---------------------------------------------------------------------
# Script entry point
# ---------------------------------------------------------------------

if __name__ == "__main__":
    DATA_PATH = Path("data/raw/telco_churn.csv")

    data = load_and_clean_raw_data(DATA_PATH)

    print("Data validation and preprocessing completed successfully.")
    print(f"Dataset shape: {data.shape}")
    print(f"Churn rate: {data[TARGET_COL].mean():.2%}")

    print("\nData types:")
    print(data.dtypes)
