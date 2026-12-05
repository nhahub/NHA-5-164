"""Deployment handoff tests; original data tests are left unchanged."""
import importlib.util
import json
from pathlib import Path

import numpy as np
import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
spec = importlib.util.spec_from_file_location("churn_predict", ROOT / "src" / "training" / "predict.py")
predict = importlib.util.module_from_spec(spec)
spec.loader.exec_module(predict)
ARTIFACTS = ROOT / "models"


def example():
    return json.loads((ARTIFACTS / "example_request.json").read_text())[0]


def contract():
    return json.loads((ARTIFACTS / "input_contract.json").read_text())


def test_saved_artifact_prediction_is_repeatable():
    first = predict.predict_records([example()])
    second = predict.predict_records([example()])
    assert first == second
    assert 0 <= first[0]["churn_probability"] <= 1
    assert first[0]["churn_prediction"] == int(first[0]["churn_probability"] >= first[0]["threshold"])


def test_input_order_does_not_change_prediction():
    r = example()
    reordered = dict(reversed(list(r.items())))
    assert predict.predict_records(r) == predict.predict_records(reordered)


def test_batch_output_preserves_row_count_and_order():
    r = example()
    output = predict.predict_records([r, r])
    assert [p["row"] for p in output] == [1, 2]
    assert output[0]["churn_probability"] == output[1]["churn_probability"]


@pytest.mark.parametrize("field,value", [
    ("SeniorCitizen", 2), ("SeniorCitizen", True), ("tenure", -1),
    ("tenure", 1.5), ("tenure", 73), ("MonthlyCharges", -1),
    ("MonthlyCharges", float("inf")), ("MonthlyCharges", float("nan")),
    ("TotalCharges", "bad"), ("TotalCharges", None),
    ("Contract", "unknown"), ("gender", None),
])
def test_invalid_inputs_rejected(field, value):
    r = example()
    r[field] = value
    with pytest.raises(ValueError):
        predict.validate_records(r, contract())


def test_blank_total_charges_only_at_zero_tenure():
    r = example()
    r.update(tenure=0, TotalCharges=" ")
    X = predict.validate_records(r, contract())
    assert X.loc[0, "TotalCharges"] == 0.0
    r["tenure"] = 1
    with pytest.raises(ValueError):
        predict.validate_records(r, contract())


@pytest.mark.parametrize("payload", [[], None, "invalid", [42]])
def test_invalid_payload_shape_rejected(payload):
    with pytest.raises(ValueError):
        predict.validate_records(payload, contract())


def test_missing_and_extra_columns_rejected():
    r = example()
    del r["Contract"]
    with pytest.raises(ValueError):
        predict.validate_records(r, contract())
    r = example()
    r["Churn"] = 1
    with pytest.raises(ValueError):
        predict.validate_records(r, contract())


def test_numeric_strings_accepted():
    r = example()
    for name in contract()["numeric_columns"]:
        r[name] = str(r[name])
    assert predict.predict_records(r) == predict.predict_records(example())


def test_frozen_evaluation_metrics_are_internally_consistent():
    meta = json.loads((ARTIFACTS / "metrics.json").read_text())
    for split in ["oof_selected_threshold", "test_selected_threshold"]:
        m = meta[split]
        tn, fp, fn, tp = np.array(m["confusion_matrix_labels_0_1"]).ravel()
        assert tn + fp + fn + tp == m["rows"]
        assert m["accuracy"] == pytest.approx((tp + tn) / m["rows"])
        assert m["recall_class_1"] == pytest.approx(tp / (tp + fn))
    assert meta["pipeline_refit_on_train_plus_validation"]
