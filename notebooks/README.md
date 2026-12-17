# Notebooks — Day 65: Assignment Priority

## Inventory
- `day65_assignment_priority.ipynb`: End-to-end reproducible Kaggle GPU (`Tesla T4`, Python `3.13.16`, PyTorch `2.11.0+cu130`) experiment notebook.

## Execution Pipeline & Reproducibility
1. **Environment & Seed (`seed = 42`):** Pins `random`, `numpy`, `torch`, and `PYTHONHASHSEED`; saves `reports/experiment_config.json`.
2. **3-Source Discovery & Domain Selection:** Audits `ai_task_priority/daily_life_tasks_10000.csv` (`10,000` rows, 3 classes), `task_scheduling_priority` (2-class cloud VM), and `oulad_full_32k_students` (7 VLE tables); selects `daily_life_tasks_10000.csv`, removes `26` exact duplicates -> `9,974` unique tasks.
3. **Stratified Split (`70/15/15`) & Train-Only Feature Engineering:** Splits into `6,981` train, `1,496` val, `1,497` test; builds `135` features (`Category` frequency/one-hot + `Task` length/digit + 128-dim TF-IDF 1–2 gram) fit strictly on train and saves `models/feature_encoder.json`.
4. **4-Model Benchmark:** Compares `baseline_majority`, `logreg_balanced`, `hist_gbc`, and `tabular_mlp_pytorch` on Validation Macro-F1 (`0.8707` champion).
5. **Held-Out Test & ONNX Export:** Evaluates `tabular_mlp_pytorch` once on test (`Macro-F1 = 0.8742`, `BalAcc = 0.9007`, `Acc = 0.9038`), exports `models/assignment_priority.onnx` (`opset=17`, `diff = 2.98e-08`, `0.03 ms` CPU), generates SHA-256 `reports/artifact_manifest.json`, and packages `day65_assignment_priority_artifacts.zip`.
