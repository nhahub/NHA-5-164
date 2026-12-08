# Serving artifacts

`models/` is the canonical directory used by the FastAPI service, Docker build and `src/training/predict.py`. Keep model, metrics and input contract together. The serving code checks the model checksum before loading.

The original seven artifacts in `abdalmoneim_ml/artifacts/` had identical Git blob SHAs at commit `58bbea1`. They are retained for contribution traceability, not used as a second active serving model. Identical Git blobs are stored once.
