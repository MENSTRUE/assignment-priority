# Reproducibility, Backup & Disaster Recovery

## 1. Running Inference Without Retraining (Local CPU)
Inference-ready artifacts (`models/assignment_priority.onnx` and `models/feature_encoder.json`) are committed directly to GitHub:

```powershell
git clone https://github.com/MENSTRUE/assignment-priority.git
Set-Location assignment-priority
pip install -r backend\requirements.txt
python scripts\verify_repo.py

$env:PYTHONPATH = "$PWD\backend"
pytest backend\tests -v

Set-Location frontend
npm install
npm run build
Set-Location ..

$env:PYTHONPATH = "$PWD\backend"
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

## 2. SHA-256 Checksum Verification
```powershell
Get-FileHash models\assignment_priority.onnx, models\feature_encoder.json, models\tabular_mlp.pt, models\hist_gbc.joblib, models\logreg_balanced.joblib, models\model_metadata.json -Algorithm SHA256
```
Compare output hashes with `reports/artifact_manifest.json`.

## 3. Full Training Reproduction (Kaggle GPU)
1. Place `daily_life_tasks_10000.csv` under `/kaggle/input/datasets/loliwibu/day-65-dataset/day65_assignment_priority/ai_task_priority/`.
2. Run `notebooks/day65_assignment_priority.ipynb` on Kaggle GPU (`Tesla T4`, `seed = 42`).
3. Extract `day65_assignment_priority_artifacts.zip` into the repository root.

## 4. Backup & Disaster Recovery
- **Code, ONNX Model, JSON Encoder & Reports:** Backed up on GitHub (`https://github.com/MENSTRUE/assignment-priority.git`, `main` branch).
- **Fast Recovery (< 5 minutes):** Clone, install dependencies, build frontend, and run Uvicorn on any CPU machine without GPU or raw dataset downloads.
