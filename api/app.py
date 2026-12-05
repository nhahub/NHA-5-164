"""FastAPI serving application for the trained Customer Churn model."""
from __future__ import annotations

from contextlib import asynccontextmanager
from pathlib import Path
from typing import Any
import hashlib
import json
import logging
import time

import joblib
from fastapi import Body, FastAPI, HTTPException, Request
from threadpoolctl import threadpool_limits

from src.training.predict import validate_records

PROJECT_ROOT = Path(__file__).resolve().parents[1]
MODEL_DIR = PROJECT_ROOT / "models"

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("customer_churn_api")


def load_model_artifacts():
    """Load and verify the model plus its matching metadata once at startup."""
    model_path = MODEL_DIR / "churn_pipeline.joblib"
    metrics_path = MODEL_DIR / "metrics.json"
    contract_path = MODEL_DIR / "input_contract.json"

    for path in (model_path, metrics_path, contract_path):
        if not path.is_file():
            raise FileNotFoundError(f"Missing model artifact: {path}")

    metrics = json.loads(metrics_path.read_text(encoding="utf-8"))
    contract = json.loads(contract_path.read_text(encoding="utf-8"))

    actual_hash = hashlib.sha256(model_path.read_bytes()).hexdigest()
    if actual_hash != metrics["model_sha256"]:
        raise RuntimeError("Model checksum does not match metrics.json")

    model = joblib.load(model_path)

    if list(model.feature_names_in_) != contract["feature_order"]:
        raise RuntimeError("Model features do not match input contract")
    if list(model.classes_) != metrics["class_order"]:
        raise RuntimeError("Model class order does not match metrics.json")

    threshold = float(metrics["threshold"])
    if not 0 <= threshold <= 1:
        raise RuntimeError("Invalid prediction threshold")
    positive_index = list(model.classes_).index(1)

    return contract, metrics, model, threshold, positive_index


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Load model artifacts once when the API starts."""
    (
        contract,
        metrics,
        model,
        threshold,
        positive_index,
    ) = load_model_artifacts()

    app.state.contract = contract
    app.state.metrics = metrics
    app.state.model = model
    app.state.threshold = threshold
    app.state.positive_index = positive_index

    logger.info("Model loaded successfully")
    yield
    logger.info("API shutting down")


app = FastAPI(
    title="Customer Churn Prediction API",
    description="Machine Learning Churn Prediction Service",
    version="1.0.0",
    lifespan=lifespan,
)


@app.middleware("http")
async def monitor_requests(request: Request, call_next):
    """Log request metadata and latency without logging customer payloads."""
    start_time = time.perf_counter()
    status_code = 500
    try:
        response = await call_next(request)
        status_code = response.status_code
        return response
    finally:
        duration_ms = round((time.perf_counter() - start_time) * 1000, 2)
        logger.info(
            json.dumps(
                {
                    "event": "http_request",
                    "method": request.method,
                    "path": request.url.path,
                    "status_code": status_code,
                    "duration_ms": duration_ms,
                }
            )
        )


@app.get("/")
def home():
    return {
        "service": "Customer Churn Prediction API",
        "docs": "/docs",
        "health": "/health",
        "prediction": "/predict",
    }


@app.get("/health")
def health(request: Request):
    return {
        "status": "healthy",
        "selected_model": request.app.state.metrics["selected_model"],
        "threshold": request.app.state.threshold,
    }


@app.post("/predict")
def predict(request: Request, payload: Any = Body(...)):
    """Validate customer records and return model scores/classifications."""
    try:
        features = validate_records(payload, request.app.state.contract)
        with threadpool_limits(limits=2):
            probabilities = request.app.state.model.predict_proba(features)[
                :, request.app.state.positive_index
            ]

        threshold = request.app.state.threshold
        results = []
        for index, probability in enumerate(probabilities):
            results.append(
                {
                    "row": index + 1,
                    "churn_probability": float(probability),
                    "churn_prediction": int(probability >= threshold),
                    "threshold": threshold,
                    "selected_model": request.app.state.metrics["selected_model"],
                }
            )
        return results

    except (ValueError, KeyError, TypeError) as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except Exception as exc:  # Keep internal details out of client responses.
        logger.exception("Prediction failed")
        raise HTTPException(
            status_code=500,
            detail="Prediction failed. Check API logs.",
        ) from exc
