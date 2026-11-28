
"""Preprocessing utilities for the Telco Customer Churn project."""

from pathlib import Path

import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from src.data.validate import (
    EXPECTED_CATEGORICAL_COLS,
    EXPECTED_NUMERIC_COLS,
)


def build_preprocessor() -> ColumnTransformer:
    """
    Build an unfitted preprocessing pipeline for numeric and categorical features.

    The returned transformer must be fitted on training data only
    to prevent data leakage.
    """

    # Numeric features: fill missing values, then standardize the scale.
    numeric_transformer = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]
    )

    # Categorical features: fill missing values, then encode categories.
    categorical_transformer = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            (
                "onehot",
                OneHotEncoder(
                    handle_unknown="ignore",
                    sparse_output=False,
                ),
            ),
        ]
    )

    # Apply the appropriate pipeline to each feature group.
    preprocessor = ColumnTransformer(
        transformers=[
            ("num", numeric_transformer, EXPECTED_NUMERIC_COLS),
            ("cat", categorical_transformer, EXPECTED_CATEGORICAL_COLS),
        ],
        remainder="drop",
    )

    return preprocessor


def split_and_save_datasets(
    df: pd.DataFrame,
    output_dir: str | Path | None = None,
    random_state: int = 42,
) -> dict[str, pd.DataFrame]:
    """
    Split the cleaned dataset into stratified train, validation,
    and test sets, then save them as CSV files.

    Split ratios:
        Train: 70%
        Validation: 15%
        Test: 15%
    """

    if df.empty:
        raise ValueError("The dataset is empty.")

    if "Churn" not in df.columns:
        raise ValueError("The dataset must contain the 'Churn' target column.")

    if df.isnull().any().any():
        raise ValueError("The dataset contains missing values.")

    # Separate features and target.
    X = df.drop(columns=["Churn"])
    y = df["Churn"]

    # First split: 70% training and 30% temporary data.
    X_train, X_temp, y_train, y_temp = train_test_split(
        X,
        y,
        test_size=0.30,
        random_state=random_state,
        stratify=y,
    )

    # Second split: divide the temporary data equally into validation and test.
    X_val, X_test, y_val, y_test = train_test_split(
        X_temp,
        y_temp,
        test_size=0.50,
        random_state=random_state,
        stratify=y_temp,
    )

    # Recombine features and target for saving.
    train_df = X_train.assign(Churn=y_train)
    val_df = X_val.assign(Churn=y_val)
    test_df = X_test.assign(Churn=y_test)

    # Set the default output directory inside the project.
    if output_dir is None:
        project_root = Path(__file__).resolve().parents[2]
        output_dir = project_root / "data" / "processed"
    else:
        output_dir = Path(output_dir)

    output_dir.mkdir(parents=True, exist_ok=True)

    # Save the three datasets.
    train_df.to_csv(output_dir / "train.csv", index=False)
    val_df.to_csv(output_dir / "val.csv", index=False)
    test_df.to_csv(output_dir / "test.csv", index=False)

    return {
        "train": train_df,
        "validation": val_df,
        "test": test_df,
    }
