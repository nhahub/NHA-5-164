
"""Tests for data validation and preprocessing."""

from pathlib import Path

import pandas as pd
import pytest

from src.data.validate import load_and_clean_raw_data
from src.data.preprocess import (
    build_preprocessor,
    split_and_save_datasets,
)


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DATA_PATH = PROJECT_ROOT / "data" / "raw" / "telco_churn.csv"


@pytest.fixture(scope="module")
def cleaned_data():
    """Load and clean the original dataset once for all tests."""
    return load_and_clean_raw_data(RAW_DATA_PATH)


def test_raw_dataset_exists():
    """Check that the original dataset is available."""
    assert RAW_DATA_PATH.exists()


def test_cleaned_data_shape(cleaned_data):
    """Check the expected number of records and columns."""
    assert cleaned_data.shape == (7043, 20)


def test_no_missing_values(cleaned_data):
    """Ensure that the cleaned dataset contains no missing values."""
    assert cleaned_data.isnull().sum().sum() == 0


def test_target_encoding(cleaned_data):
    """Ensure that Churn is encoded as binary values."""
    assert set(cleaned_data["Churn"].unique()).issubset({0, 1})


def test_customer_id_removed(cleaned_data):
    """Ensure that the identifier is not used as a model feature."""
    assert "customerID" not in cleaned_data.columns


def test_preprocessor_configuration():
    """Check that the preprocessor is created without fitting."""
    preprocessor = build_preprocessor()

    assert preprocessor.remainder == "drop"

    transformers = {
        name: transformer
        for name, transformer, columns in preprocessor.transformers
    }

    assert set(transformers.keys()) == {"num", "cat"}

    assert transformers["num"].named_steps["imputer"].strategy == "median"
    assert "scaler" in transformers["num"].named_steps

    assert (
        transformers["cat"].named_steps["imputer"].strategy
        == "most_frequent"
    )

    encoder = transformers["cat"].named_steps["onehot"]
    assert encoder.handle_unknown == "ignore"


def test_split_and_save_datasets(cleaned_data, tmp_path):
    """Check dataset splitting, class distribution, and saved files."""
    splits = split_and_save_datasets(
        cleaned_data,
        output_dir=tmp_path,
        random_state=42,
    )

    expected_rows = {
        "train": 4930,
        "validation": 1056,
        "test": 1057,
    }

    expected_files = {
        "train": "train.csv",
        "validation": "val.csv",
        "test": "test.csv",
    }

    for name, expected_count in expected_rows.items():
        split = splits[name]

        assert len(split) == expected_count
        assert split.isnull().sum().sum() == 0
        assert split.shape[1] == 20

        saved_file = tmp_path / expected_files[name]
        assert saved_file.exists()

        saved_data = pd.read_csv(saved_file)

        assert len(saved_data) == expected_count
        assert saved_data.isnull().sum().sum() == 0
        assert set(saved_data.columns) == set(cleaned_data.columns)

        # Churn distribution should remain close to the original.
        assert abs(
            saved_data["Churn"].mean() - cleaned_data["Churn"].mean()
        ) < 0.01
