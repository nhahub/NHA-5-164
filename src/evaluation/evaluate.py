"""Evaluate the saved churn pipeline on the held-out test split.

Reads churn_pipeline.joblib and metrics.json (for the threshold) from the model
directory, scores test.csv once, and writes evaluation.json in the layout that
the SageMaker ConditionStep reads: binary_classification_metrics.roc_auc.value
"""
import argparse
import json
import tarfile
from pathlib import Path

import joblib
import pandas as pd
from sklearn.metrics import (
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)

TARGET_COL = "Churn"


def find_model_dir(model_path: Path) -> Path:
    """Return the folder holding churn_pipeline.joblib, extracting model.tar.gz if needed."""
    if (model_path / "churn_pipeline.joblib").exists():
        return model_path
    archive = model_path / "model.tar.gz"
    if archive.exists():
        with tarfile.open(archive, "r:gz") as tar:
            tar.extractall(path=model_path)
        return model_path
    raise FileNotFoundError(f"No churn_pipeline.joblib or model.tar.gz in {model_path}")


def run_evaluation(model_dir: str, test_dir: str, output_dir: str) -> dict:
    model_path = find_model_dir(Path(model_dir))
    pipeline = joblib.load(model_path / "churn_pipeline.joblib")
    meta = json.loads((model_path / "metrics.json").read_text(encoding="utf-8"))
    threshold = float(meta["threshold"])

    test_path = Path(test_dir)
    test_csv = test_path if test_path.suffix == ".csv" else test_path / "test.csv"
    df = pd.read_csv(test_csv)
    y_true = df[TARGET_COL]
    X = df.drop(columns=[TARGET_COL])

    y_prob = pipeline.predict_proba(X)[:, 1]
    y_pred = (y_prob >= threshold).astype(int)
    tn, fp, fn, tp = confusion_matrix(y_true, y_pred).ravel()

    report = {
        "binary_classification_metrics": {
            "roc_auc": {"value": round(float(roc_auc_score(y_true, y_prob)), 4)},
            "f1": {"value": round(float(f1_score(y_true, y_pred, zero_division=0)), 4)},
            "recall": {"value": round(float(recall_score(y_true, y_pred, zero_division=0)), 4)},
            "precision": {"value": round(float(precision_score(y_true, y_pred, zero_division=0)), 4)},
            "threshold_used": threshold,
            "confusion_matrix": {"tn": int(tn), "fp": int(fp), "fn": int(fn), "tp": int(tp)},
        }
    }

    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "evaluation.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print("Test Evaluation Report:", json.dumps(report, indent=2))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--model-dir", default="/opt/ml/processing/model")
    parser.add_argument("--test-dir", default="/opt/ml/processing/test")
    parser.add_argument("--output-dir", default="/opt/ml/processing/evaluation")
    args = parser.parse_args()
    run_evaluation(args.model_dir, args.test_dir, args.output_dir)
