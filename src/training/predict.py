"""Batch inference for the trusted fitted pipeline and its metrics.json metadata.

python src/training/predict.py --input models/example_request.json
Output is JSON on stdout, or use --output predictions.json.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from threadpoolctl import threadpool_limits

HERE = Path(__file__).resolve().parent
MODELS_DIR = HERE.parents[1] / "models"


def validate_records(payload, contract):
    records = [payload] if isinstance(payload, dict) else payload
    if not isinstance(records, list) or not records:
        raise ValueError("Input must be a nonempty JSON object or list of objects")
    columns = contract["feature_order"]
    clean = []
    for row_number, record in enumerate(records, 1):
        if not isinstance(record, dict):
            raise ValueError(f"Row {row_number}: expected an object")
        missing = set(columns) - set(record)
        extra = set(record) - set(columns)
        if missing or extra:
            raise ValueError(f"Row {row_number}: missing={sorted(missing)}, unexpected={sorted(extra)}")
        r = record.copy()
        for key in contract["numeric_columns"]:
            value = r[key]
            if key == "TotalCharges" and (value is None or (isinstance(value, str) and not value.strip())):
                # tenure has already been converted, as it precedes TotalCharges.
                if r["tenure"] != 0:
                    raise ValueError(f"Row {row_number}: blank TotalCharges is allowed only at tenure=0")
                value = 0.0
            if value is None or isinstance(value, (bool, list, dict)):
                raise ValueError(f"Row {row_number}: invalid numeric field {key}")
            try:
                number = float(value)
            except (ValueError, TypeError, OverflowError):
                raise ValueError(f"Row {row_number}: invalid numeric field {key}") from None
            if not np.isfinite(number):
                raise ValueError(f"Row {row_number}: {key} must be finite")
            r[key] = number
        if r["SeniorCitizen"] not in (0, 1):
            raise ValueError(f"Row {row_number}: SeniorCitizen must be 0 or 1")
        if not 0 <= r["tenure"] <= 72 or not r["tenure"].is_integer():
            raise ValueError(f"Row {row_number}: tenure must be an integer from 0 to 72")
        if r["MonthlyCharges"] < 0 or r["TotalCharges"] < 0:
            raise ValueError(f"Row {row_number}: charges must be nonnegative")
        for key, allowed in contract["categorical_values"].items():
            if not isinstance(r[key], str) or r[key] not in allowed:
                raise ValueError(f"Row {row_number}: unsupported category for {key}")
        clean.append(r)
    return pd.DataFrame(clean, columns=columns)


def predict_records(payload, artifact_dir=MODELS_DIR):
    artifact_dir = Path(artifact_dir)
    contract = json.loads((artifact_dir / "input_contract.json").read_text(encoding="utf-8"))
    meta = json.loads((artifact_dir / "metrics.json").read_text(encoding="utf-8"))
    X = validate_records(payload, contract)
    # joblib is pickle-based: load only artifacts from a trusted source.
    import hashlib
    path = artifact_dir / "churn_pipeline.joblib"
    if hashlib.sha256(path.read_bytes()).hexdigest() != meta["model_sha256"]:
        raise ValueError("Model checksum differs from metadata; restore the matching artifact pair")
    pipe = joblib.load(path)
    if list(pipe.feature_names_in_) != contract["feature_order"]:
        raise ValueError("Input contract does not match fitted pipeline")
    if list(pipe.classes_) != meta["class_order"]:
        raise ValueError("Class order differs from metadata")
    positive_index = list(pipe.classes_).index(1)
    with threadpool_limits(limits=2):
        p = pipe.predict_proba(X)[:, positive_index]
    threshold = float(meta["threshold"])
    if not 0 <= threshold <= 1:
        raise ValueError("Threshold is outside [0,1]")
    return [
        {"row": i + 1, "churn_probability": float(prob),
         "churn_prediction": int(prob >= threshold), "threshold": threshold,
         "selected_model": meta["selected_model"]}
        for i, prob in enumerate(p)
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--artifact-dir", type=Path, default=MODELS_DIR)
    args = parser.parse_args()
    try:
        result = predict_records(json.loads(args.input.read_text(encoding="utf-8-sig")), args.artifact_dir)
    except (ValueError, KeyError, FileNotFoundError) as exc:
        parser.exit(2, f"Input/artifact error: {exc}\n")
    text = json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False) + "\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    else:
        print(text, end="")


if __name__ == "__main__":
    main()
