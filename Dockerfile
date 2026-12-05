FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt requirements-api.txt ./

RUN python -m pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements-api.txt

RUN useradd --create-home --shell /usr/sbin/nologin appuser

COPY --chown=appuser:appuser api ./api
COPY --chown=appuser:appuser src ./src

RUN mkdir -p models && chown appuser:appuser models
COPY --chown=appuser:appuser models/churn_pipeline.joblib models/
COPY --chown=appuser:appuser models/metrics.json models/
COPY --chown=appuser:appuser models/input_contract.json models/

EXPOSE 8000
USER appuser

CMD ["uvicorn", "api.app:app", "--host", "0.0.0.0", "--port", "8000"]
