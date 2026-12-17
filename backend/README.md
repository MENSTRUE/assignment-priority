# Backend — FastAPI & ONNX Runtime CPU Service

## Architecture
Modular FastAPI application under `backend/app/` (no `torch` or `scikit-learn` required at runtime):
- `core/config.py`: Resolves paths to `models/`, `reports/`, and `frontend/dist/`.
- `core/presets.py`: Priority guidance text and 5 preset tasks mapped dynamically to encoder categories.
- `inference/onnx_priority_classifier.py`: Loads `models/feature_encoder.json` and `models/assignment_priority.onnx` (`CPUExecutionProvider`), computes exact 135-feature vectors (sublinear L2-normalized TF-IDF 1–2 gram + category encodings + length/digit features), applies softmax, calculates urgency score (`0–100`), and records stage-by-stage CPU latency.
- `services/queue_service.py`: In-memory auto-sorted study queue (`HIGH -> MEDIUM -> LOW` by urgency score, completed items pushed to bottom) with CSV export and zero disk retention.
- `services/metrics_service.py`: Reads verified JSON/CSV reports from `reports/`.
- `api/routes/`: `health.py`, `metrics.py`, `triage.py`.

## Endpoints
- `GET /api/health` · `GET /api/metrics` · `GET /api/presets`
- `POST /api/triage` · `POST /api/triage/batch` · `POST /api/triage/csv`
- `GET /api/queue` · `PATCH /api/queue/{id}/toggle` · `DELETE /api/queue/{id}` · `DELETE /api/queue` · `GET /api/queue/csv`

## Setup, Run & Tests (PowerShell)
```powershell
pip install -r backend\requirements.txt
$env:PYTHONPATH = "$PWD\backend"
pytest backend\tests -v
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```
