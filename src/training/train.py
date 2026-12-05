
"""Train, tune and compare churn classifiers.

Local run:
    python src/training/train.py

SageMaker-style run:
    python train.py \
        --train /path/to/train \
        --validation /path/to/validation \
        --test /path/to/test \
        --output-dir /opt/ml/model

The supplied test split is evaluated after model and threshold selection.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import sys
import time
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import scipy
import sklearn

from scipy.stats import loguniform, randint

from sklearn.calibration import CalibratedClassifierCV
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import (
    GradientBoostingClassifier,
    RandomForestClassifier,
)
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    average_precision_score,
    brier_score_loss,
    confusion_matrix,
    f1_score,
    log_loss,
    precision_recall_curve,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import (
    GridSearchCV,
    RandomizedSearchCV,
    RepeatedStratifiedKFold,
    StratifiedKFold,
    cross_val_predict,
    cross_validate,
)
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier

from threadpoolctl import threadpool_limits


# --------------------------------------------------
# Project paths and imports
# --------------------------------------------------

HERE = Path(__file__).resolve().parent

# Supports both:
# Local: project/src/training/train.py
# SageMaker: /opt/ml/code/train.py (src/ is copied next to it)
ROOT = HERE

while ROOT != ROOT.parent and not (ROOT / "src").is_dir():
    ROOT = ROOT.parent

if not (ROOT / "src").is_dir():
    raise FileNotFoundError(
        "Could not locate the project root containing the src folder."
    )

sys.path.insert(0, str(ROOT))

from src.data.preprocess import build_preprocessor
from src.data.validate import (
    ALLOWED_CATEGORIES,
    EXPECTED_NUMERIC_COLS,
)


SEED = 42

MODEL_POOL = [
    "logistic",
    "knn",
    "gaussian_nb",
    "decision_tree",
    "random_forest",
    "rbf_svc_calibrated",
    "gradient_boosting",
]

FINAL_ELIGIBLE = [
    "logistic",
    "knn",
    "random_forest",
]


# --------------------------------------------------
# Utility functions
# --------------------------------------------------

def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    path.write_text(
        json.dumps(
            value,
            indent=2,
            ensure_ascii=False,
            allow_nan=False,
        ) + "\n",
        encoding="utf-8",
    )


def resolve_csv_path(path, filename):
    """
    Accept either a CSV file path or a directory containing the CSV.
    """

    path = Path(path)

    if path.is_dir():
        path = path / filename

    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {path}"
        )

    return path.resolve()


def make_pipeline(classifier):
    return Pipeline([
        ("preprocessing", build_preprocessor()),
        ("classifier", classifier),
    ])


def probabilities(pipe, X):
    classes = list(pipe.classes_)
    return pipe.predict_proba(X)[:, classes.index(1)]


# --------------------------------------------------
# Evaluation
# --------------------------------------------------

def evaluate(y, p, threshold):

    pred = (p >= threshold).astype(int)

    return {
        "rows": int(len(y)),
        "threshold": float(threshold),

        "accuracy": float(
            accuracy_score(y, pred)
        ),

        "precision_class_1": float(
            precision_score(y, pred, zero_division=0)
        ),

        "recall_class_1": float(
            recall_score(y, pred, zero_division=0)
        ),

        "f1_class_1": float(
            f1_score(y, pred, zero_division=0)
        ),

        "roc_auc": float(
            roc_auc_score(y, p)
        ),

        "average_precision": float(
            average_precision_score(y, p)
        ),

        "brier_score": float(
            brier_score_loss(y, p)
        ),

        "log_loss": float(
            log_loss(y, p, labels=[0, 1])
        ),

        "confusion_matrix_labels_0_1": (
            confusion_matrix(
                y,
                pred,
                labels=[0, 1],
            ).tolist()
        ),
    }


def select_f1_threshold(y, p):

    precision, recall, thresholds = (
        precision_recall_curve(y, p)
    )

    f1 = (
        2 * precision[:-1] * recall[:-1]
        / np.maximum(
            precision[:-1] + recall[:-1],
            1e-15,
        )
    )

    best = np.flatnonzero(
        np.isclose(
            f1,
            f1.max(),
            atol=1e-12,
            rtol=0,
        )
    )

    i = min(
        best,
        key=lambda j: (
            abs(float(thresholds[j]) - 0.5),
            float(thresholds[j]),
        ),
    )

    return float(thresholds[i])


# --------------------------------------------------
# Model searches
# --------------------------------------------------

def build_searches(cv):

    searches = {

        "logistic": GridSearchCV(
            make_pipeline(
                LogisticRegression(
                    max_iter=5000,
                    random_state=SEED,
                )
            ),

            {
                "classifier__C": (
                    np.logspace(-2, 2, 9).tolist()
                ),
                "classifier__class_weight": [
                    None,
                    "balanced",
                ],
            },

            scoring="average_precision",
            cv=cv,
            n_jobs=2,
            refit=True,
        ),

        "knn": GridSearchCV(
            make_pipeline(
                KNeighborsClassifier()
            ),

            {
                "classifier__n_neighbors": [
                    3, 5, 11, 21, 35, 51
                ],
                "classifier__weights": [
                    "uniform",
                    "distance",
                ],
            },

            scoring="average_precision",
            cv=cv,
            n_jobs=2,
            refit=True,
        ),

        "gaussian_nb": GridSearchCV(
            make_pipeline(
                GaussianNB()
            ),

            {
                "classifier__var_smoothing": (
                    np.logspace(-9, -1, 9).tolist()
                ),
            },

            scoring="average_precision",
            cv=cv,
            n_jobs=2,
            refit=True,
        ),

        "decision_tree": GridSearchCV(
            make_pipeline(
                DecisionTreeClassifier(
                    random_state=SEED
                )
            ),

            {
                "classifier__max_depth": [
                    3, 5, 8, None
                ],
                "classifier__min_samples_leaf": [
                    1, 5, 20
                ],
                "classifier__class_weight": [
                    None,
                    "balanced",
                ],
                "classifier__criterion": [
                    "gini",
                    "entropy",
                ],
            },

            scoring="average_precision",
            cv=cv,
            n_jobs=2,
            refit=True,
        ),

        "rbf_svc_calibrated": GridSearchCV(
            make_pipeline(
                CalibratedClassifierCV(
                    SVC(random_state=SEED),
                    cv=3,
                )
            ),

            {
                "classifier__estimator__C": [
                    1.0,
                    10.0,
                ],
                "classifier__estimator__gamma": [
                    "scale",
                ],
                "classifier__estimator__class_weight": [
                    None,
                    "balanced",
                ],
            },

            scoring="average_precision",
            cv=cv,
            n_jobs=2,
            refit=True,
        ),

        "random_forest": RandomizedSearchCV(
            make_pipeline(
                RandomForestClassifier(
                    random_state=SEED,
                    n_jobs=1,
                )
            ),

            {
                "classifier__n_estimators": [
                    300, 500
                ],
                "classifier__max_depth": [
                    None, 6, 10, 16
                ],
                "classifier__min_samples_leaf": [
                    1, 3, 5, 10
                ],
                "classifier__max_features": [
                    "sqrt",
                    "log2",
                ],
                "classifier__class_weight": [
                    None,
                    "balanced",
                ],
            },

            n_iter=16,
            scoring="average_precision",
            cv=cv,
            n_jobs=2,
            refit=True,
            random_state=SEED,
        ),

        "gradient_boosting": RandomizedSearchCV(
            make_pipeline(
                GradientBoostingClassifier(
                    random_state=SEED
                )
            ),

            {
                "classifier__learning_rate": (
                    loguniform(0.02, 0.3)
                ),
                "classifier__n_estimators": (
                    randint(50, 301)
                ),
                "classifier__max_depth": [
                    2, 3, 4
                ],
                "classifier__min_samples_leaf": [
                    1, 5, 20
                ],
                "classifier__subsample": [
                    0.7, 1.0
                ],
            },

            n_iter=16,
            scoring="average_precision",
            cv=cv,
            n_jobs=2,
            refit=True,
            random_state=SEED,
        ),
    }

    return searches


# --------------------------------------------------
# Main training workflow
# --------------------------------------------------

def main():

    parser = argparse.ArgumentParser(
        description=__doc__
    )

    parser.add_argument(
        "--train",
        type=Path,
        default=os.environ.get(
            "SM_CHANNEL_TRAIN",
            str(ROOT / "data/processed/train.csv"),
        ),
    )

    parser.add_argument(
        "--validation",
        type=Path,
        default=os.environ.get(
            "SM_CHANNEL_VALIDATION",
            str(ROOT / "data/processed/val.csv"),
        ),
    )

    parser.add_argument(
        "--test",
        type=Path,
        default=os.environ.get(
            "SM_CHANNEL_TEST",
            str(ROOT / "data/processed/test.csv"),
        ),
    )

    parser.add_argument(
        "--output-dir",
        type=Path,
        default=os.environ.get(
            "SM_MODEL_DIR",
            str(ROOT / "models"),
        ),
    )

    args = parser.parse_args()

    train_path = resolve_csv_path(
        args.train,
        "train.csv",
    )

    val_path = resolve_csv_path(
        args.validation,
        "val.csv",
    )

    test_path = resolve_csv_path(
        args.test,
        "test.csv",
    )

    out = args.output_dir.resolve()

    if out == ROOT or ROOT.is_relative_to(out):
        raise ValueError(
            "Use a dedicated output directory, "
            "not the project root or an ancestor."
        )

    out.mkdir(
        parents=True,
        exist_ok=True,
    )

    print("Starting churn model training...", flush=True)
    print(f"Train: {train_path}", flush=True)
    print(f"Validation: {val_path}", flush=True)
    print(f"Test: {test_path}", flush=True)
    print(f"Output: {out}", flush=True)

    # Load train and validation.
    train = pd.read_csv(train_path)
    val = pd.read_csv(val_path)

    if list(
        train.drop(columns="Churn").columns
    ) != list(
        val.drop(columns="Churn").columns
    ):
        raise ValueError(
            "Train/validation columns differ"
        )

    dev = pd.concat(
        [train, val],
        ignore_index=True,
    )

    X_dev = dev.drop(columns="Churn")
    y_dev = dev["Churn"]

    # Cross-validation setup.
    search_cv = StratifiedKFold(
        n_splits=5,
        shuffle=True,
        random_state=SEED,
    )

    compare_cv = RepeatedStratifiedKFold(
        n_splits=5,
        n_repeats=3,
        random_state=123,
    )

    scoring = {
        "average_precision": "average_precision",
        "roc_auc": "roc_auc",
        "neg_brier": "neg_brier_score",
    }

    best_pipelines = {}
    rows = []

    best_pipelines["dummy_majority"] = (
        make_pipeline(
            DummyClassifier(
                strategy="most_frequent"
            )
        )
    )

    # Hyperparameter search and model comparison.
    with threadpool_limits(limits=2):

        searches = build_searches(search_cv)

        for name, search in searches.items():

            start = time.perf_counter()

            search.fit(
                X_dev,
                y_dev,
            )

            best_pipelines[name] = (
                search.best_estimator_
            )

            print(
                f"{name}: search AP "
                f"{search.best_score_:.5f} "
                f"({time.perf_counter() - start:.1f}s) "
                f"params {search.best_params_}",
                flush=True,
            )

        for name, pipe in best_pipelines.items():

            start = time.perf_counter()

            result = cross_validate(
                pipe,
                X_dev,
                y_dev,
                scoring=scoring,
                cv=compare_cv,
                n_jobs=2,
            )

            ap = result["test_average_precision"]
            auc = result["test_roc_auc"]
            brier = -result["test_neg_brier"]

            rows.append({
                "model": name,
                "cv_average_precision_mean": float(
                    ap.mean()
                ),
                "cv_average_precision_std": float(
                    ap.std()
                ),
                "cv_roc_auc_mean": float(
                    auc.mean()
                ),
                "cv_roc_auc_std": float(
                    auc.std()
                ),
                "cv_brier_mean": float(
                    brier.mean()
                ),
                "cv_brier_std": float(
                    brier.std()
                ),
                "cv_folds": int(len(ap)),
                "eval_seconds": round(
                    time.perf_counter() - start,
                    4,
                ),
            })

            print(
                f"{name}: repeated-CV AP "
                f"{ap.mean():.5f} +- {ap.std():.5f}, "
                f"AUC {auc.mean():.5f}",
                flush=True,
            )

    comparison = pd.DataFrame(rows).sort_values(
        [
            "cv_average_precision_mean",
            "cv_roc_auc_mean",
            "model",
        ],
        ascending=[
            False,
            False,
            True,
        ],
    )

    comparison.to_csv(
        out / "cv_comparison.csv",
        index=False,
    )

    eligible = comparison.loc[
        comparison["model"].isin(
            FINAL_ELIGIBLE
        )
    ]

    if eligible.empty:
        raise RuntimeError(
            "No eligible model was available for selection."
        )

    winner = str(
        eligible.iloc[0]["model"]
    )

    pipe = best_pipelines[winner]

    print(
        "Selected model:",
        winner,
        flush=True,
    )

    # Threshold selection using out-of-fold predictions.
    oof_cv = StratifiedKFold(
        n_splits=5,
        shuffle=True,
        random_state=SEED,
    )

    with threadpool_limits(limits=2):

        oof_p = cross_val_predict(
            pipe,
            X_dev,
            y_dev,
            cv=oof_cv,
            n_jobs=2,
            method="predict_proba",
        )[:, 1]

    threshold = select_f1_threshold(
        y_dev,
        oof_p,
    )

    oof_metrics = evaluate(
        y_dev,
        oof_p,
        threshold,
    )

    # Load test only after the selection is frozen.
    test = pd.read_csv(test_path)

    X_test = test.drop(columns="Churn")
    y_test = test["Churn"]

    if list(X_dev.columns) != list(X_test.columns):
        raise ValueError(
            "Test columns differ"
        )

    with threadpool_limits(limits=2):

        pipe.fit(
            X_dev,
            y_dev,
        )

        test_p = probabilities(
            pipe,
            X_test,
        )

    test_metrics = evaluate(
        y_test,
        test_p,
        threshold,
    )

    test_default = evaluate(
        y_test,
        test_p,
        0.5,
    )

    # Save final model.
    model_path = (
        out / "churn_pipeline.joblib"
    )

    joblib.dump(
        pipe,
        model_path,
        compress=3,
    )

    loaded = joblib.load(model_path)

    with threadpool_limits(limits=2):

        reload_p = probabilities(
            loaded,
            X_test,
        )

    if not np.allclose(
        test_p,
        reload_p,
        rtol=0,
        atol=1e-12,
    ):
        raise AssertionError(
            "Predictions changed after saving/reloading."
        )

    # Feature importance.
    features = list(X_dev.columns)

    with threadpool_limits(limits=2):

        imp = permutation_importance(
            pipe,
            X_test,
            y_test,
            scoring="average_precision",
            n_repeats=10,
            random_state=SEED,
            n_jobs=2,
        )

    importance = pd.DataFrame({
        "feature": features,
        "average_precision_drop_mean": (
            imp.importances_mean
        ),
        "average_precision_drop_std": (
            imp.importances_std
        ),
    }).sort_values(
        "average_precision_drop_mean",
        ascending=False,
    )

    importance.to_csv(
        out / "feature_importance.csv",
        index=False,
    )

    # Package versions.
    versions = {
        "python": platform.python_version(),
        "pandas": pd.__version__,
        "numpy": np.__version__,
        "scipy": scipy.__version__,
        "scikit-learn": sklearn.__version__,
        "joblib": joblib.__version__,
    }

    # Training report.
    report = {
        "model_pool": MODEL_POOL,

        "model_pool_note": (
            "Seven familiar models compared; "
            "dummy is a reference baseline only."
        ),

        "final_eligible_models": FINAL_ELIGIBLE,

        "selection_rule": (
            "Highest repeated stratified 5x3 CV Average "
            "Precision among logistic, knn and random_forest."
        ),

        "threshold_rule": (
            "Maximize class-1 F1 on out-of-fold "
            "train+validation probabilities."
        ),

        "selected_model": winner,
        "threshold": threshold,
        "positive_class": 1,

        "class_order": [
            int(x)
            for x in pipe.classes_
        ],

        "training_rows": len(train),
        "validation_rows": len(val),
        "test_rows": len(test),

        "oof_selected_threshold": oof_metrics,
        "test_selected_threshold": test_metrics,
        "test_default_0_5": test_default,

        "pipeline_refit_on_train_plus_validation": True,

        "test_caveat": (
            "Test was excluded from every choice in this run, "
            "but was evaluated in earlier versions. "
            "Treat it as a second-use holdout check."
        ),

        "scope": (
            "Offline comparison on the supplied random split; "
            "not evidence of production or future-time performance."
        ),

        "versions": versions,
        "random_state": SEED,

        "selected_classifier_params": (
            pipe.named_steps[
                "classifier"
            ].get_params()
        ),

        "raw_input_feature_order": features,

        "transformed_feature_count": len(
            pipe.named_steps[
                "preprocessing"
            ].get_feature_names_out()
        ),

        "reload_probability_match_atol": 1e-12,

        "model_sha256": hashlib.sha256(
            model_path.read_bytes()
        ).hexdigest(),

        "data_sha256": {
            "train": hashlib.sha256(
                train_path.read_bytes()
            ).hexdigest(),

            "validation": hashlib.sha256(
                val_path.read_bytes()
            ).hexdigest(),

            "test": hashlib.sha256(
                test_path.read_bytes()
            ).hexdigest(),
        },
    }

    write_json(
        out / "metrics.json",
        report,
    )

    # Inference input contract.
    write_json(
        out / "input_contract.json",
        {
            "feature_order": features,

            "numeric_columns": (
                EXPECTED_NUMERIC_COLS
            ),

            "categorical_values": {
                key: sorted(values)
                for key, values
                in ALLOWED_CATEGORIES.items()
            },

            "required": features,

            "extra_fields": (
                "Rejected, including customerID and Churn"
            ),

            "missing_values": (
                "Rejected except blank/null TotalCharges "
                "when tenure=0, converted to 0.0"
            ),

            "numeric_rules": (
                "Finite; SeniorCitizen in {0,1}; "
                "integer tenure 0..72; charges nonnegative."
            ),

            "category_policy": (
                "Strict expected categories at the inference boundary."
            ),

            "output": (
                "churn_probability is the model score for Churn=1, "
                "not established as calibrated risk."
            ),
        },
    )

    # Synthetic example request.
    example = {
        "SeniorCitizen": 0,
        "tenure": 12,
        "MonthlyCharges": 65.0,
        "TotalCharges": 780.0,
        "gender": "Female",
        "Partner": "No",
        "Dependents": "No",
        "PhoneService": "Yes",
        "MultipleLines": "No",
        "InternetService": "DSL",
        "OnlineSecurity": "No",
        "OnlineBackup": "Yes",
        "DeviceProtection": "No",
        "TechSupport": "No",
        "StreamingTV": "Yes",
        "StreamingMovies": "No",
        "Contract": "Month-to-month",
        "PaperlessBilling": "Yes",
        "PaymentMethod": "Electronic check",
    }

    write_json(
        out / "example_request.json",
        [example],
    )

    print(
        json.dumps(
            {
                "selected_model": winner,
                "threshold": threshold,
                "oof": oof_metrics,
                "test": test_metrics,
            },
            indent=2,
        )
    )

    print(
        "Training workflow completed successfully."
    )

    print(
        "Saved artifacts to:",
        out,
    )


if __name__ == "__main__":
    main()

