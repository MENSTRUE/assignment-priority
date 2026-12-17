# Scripts — Repository & Model Verification

- `scripts/verify_repo.py`: Verifies the 8 fixed root directories, ensures no forbidden `datasets/` folder exists, loads `reports/test_metrics.json`, initializes `OnnxPriorityClassifier` (135 features), and executes a real ONNX CPU triage prediction.

## Usage (PowerShell)
```powershell
python scripts\verify_repo.py
```
