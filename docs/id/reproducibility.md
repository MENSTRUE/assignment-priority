# Reproduksibilitas, Backup & Disaster Recovery

## 1. Menjalankan Inferensi Tanpa Training Ulang (CPU Lokal)
Seluruh artefak siap inferensi (`models/assignment_priority.onnx` dan `models/feature_encoder.json`) sudah tersedia langsung di GitHub:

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

## 2. Verifikasi Checksum SHA-256
```powershell
Get-FileHash models\assignment_priority.onnx, models\feature_encoder.json, models\tabular_mlp.pt, models\hist_gbc.joblib, models\logreg_balanced.joblib, models\model_metadata.json -Algorithm SHA256
```
Cocokkan hasil hash dengan `reports/artifact_manifest.json`.

## 3. Reproduksi Pelatihan Ulang (Kaggle GPU)
1. Siapkan input `daily_life_tasks_10000.csv` pada path `/kaggle/input/datasets/loliwibu/day-65-dataset/day65_assignment_priority/ai_task_priority/`.
2. Jalankan `notebooks/day65_assignment_priority.ipynb` di Kaggle GPU (`Tesla T4`, `seed = 42`).
3. Ekstrak `day65_assignment_priority_artifacts.zip` ke root repo.

## 4. Strategi Backup & Pemulihan Bencana
- **Kode, Model ONNX, Encoder JSON & Laporan:** Ter-backup penuh di GitHub (`https://github.com/MENSTRUE/assignment-priority.git`, branch `main`).
- **Pemulihan Cepat (< 5 menit):** Jalankan `git clone`, `pip install`, `npm run build`, dan `uvicorn` di mesin CPU mana saja tanpa GPU atau dataset mentah.
