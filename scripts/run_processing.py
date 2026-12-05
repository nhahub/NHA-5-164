
import argparse
import shutil
import sys
from pathlib import Path

# Add the downloaded source directory to Python's import path.
sys.path.insert(0, "/opt/ml/processing/code")

from src.data.preprocess import split_and_save_datasets
from src.data.validate import load_and_clean_raw_data


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--input-csv",
        default="/opt/ml/processing/input/telco_churn.csv",
    )
    parser.add_argument(
        "--output-dir",
        default="/opt/ml/processing/output",
    )

    args = parser.parse_args()

    input_path = Path(args.input_csv)
    output_dir = Path(args.output_dir)

    print("Starting SageMaker Processing...")
    print(f"Input: {input_path}")

    cleaned_data = load_and_clean_raw_data(input_path)

    temp_dir = output_dir / "_temp"
    temp_dir.mkdir(parents=True, exist_ok=True)

    split_and_save_datasets(
        df=cleaned_data,
        output_dir=temp_dir,
        random_state=42,
    )

    # Create separate folders for SageMaker output channels.
    for channel in ["train", "validation", "test"]:
        (output_dir / channel).mkdir(parents=True, exist_ok=True)

    shutil.move(
        str(temp_dir / "train.csv"),
        str(output_dir / "train" / "train.csv"),
    )
    shutil.move(
        str(temp_dir / "val.csv"),
        str(output_dir / "validation" / "val.csv"),
    )
    shutil.move(
        str(temp_dir / "test.csv"),
        str(output_dir / "test" / "test.csv"),
    )

    shutil.rmtree(temp_dir)

    print("Processing completed successfully.")
    print(f"Output directory: {output_dir}")


if __name__ == "__main__":
    main()
