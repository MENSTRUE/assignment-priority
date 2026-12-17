# AGENTS.md — Operational Rules for Coding Agents (Day 65: Assignment Priority)

## 1. Project Context & Objectives
**Assignment Priority Studio** (Day 65 of *100 Days of Projects*) classifies English daily/academic tasks into `low`, `medium`, and `high` priorities using a pure-JSON 135-feature encoder (`models/feature_encoder.json`) and a PyTorch `TabularPriorityMLP` champion exported to ONNX Opset 17 (`models/assignment_priority.onnx`), served via FastAPI and React + TypeScript on CPU.

## 2. Source-of-Truth Priority
1. `reports/test_metrics.json`, `reports/test_per_class_metrics.csv`, `reports/validation_comparison.csv`, `reports/validation_selection.json`, `reports/dataset_audit.json`, `reports/auxiliary_sources_audit.json`, `reports/leakage_audit.json`, `reports/onnx_validation.json`, and `reports/artifact_manifest.json`.
2. `models/assignment_priority.onnx`, `models/feature_encoder.json`, `models/tabular_mlp.pt`, `models/hist_gbc.joblib`, `models/logreg_balanced.joblib`, and `models/model_metadata.json`.
3. `notebooks/day65_assignment_priority.ipynb`.
4. `backend/` and `frontend/` source code.

## 3. Existing Repository Structure & Filesystem Invariants
- Preserve top-level directories: `notebooks/`, `models/`, `reports/`, `assets/`, `backend/`, `frontend/`, `docs/`, `scripts/`.
- Never create or commit a `datasets/` folder.
- Never overwrite experimental artifacts in `models/` or `reports/` unless a full reproducible retraining is explicitly requested.
- Keep `backend/AGENTS.md` and `frontend/AGENTS.md` synchronized with this root file.

## 4. Before–Now–Next
- **Before:** Majority baseline (`Val Macro-F1 = 0.2666`, always predicting `medium`).
- **Now:** Clean `9,974`-task corpus (`26` duplicates removed), `tabular_mlp_pytorch` champion (`Val Macro-F1 = 0.8707`, `Test Macro-F1 = 0.8742`, `Test BalAcc = 0.9007`, `Test Acc = 0.9038`), ONNX CPU export (`diff = 2.98e-08`, `0.03 ms` CPU), FastAPI + React studio (`verify_repo.py` and `5/5 pytest` passing).
- **Next:** Shorten UI presets in `backend/app/core/presets.py` to match the `2–4` word training distribution, address length-feature OOD bias (`txt__char_len`), and record verified upstream Kaggle URLs/licenses for `daily_life_tasks_10000.csv`.

## 5. Dataset Handling, Leakage Prevention & Scientific Integrity
- Never fabricate upstream Kaggle URLs or licenses not present in verified logs; mark unverified metadata explicitly.
- Keep `task_scheduling_priority` (2-class cloud VM) and `oulad_full_32k_students` (OULAD VLE logs) separated from training.
- Reconstruct the exact 135 train-only features defined in `models/feature_encoder.json` without refitting on validation/test data.
- Clearly distinguish validation (`0.8707`) vs held-out test (`0.8742`), and in-domain short tasks (`2–4` words) vs out-of-distribution long sentences.

## 6. Coding Standards, API Contracts & Privacy
- **Backend (`backend/app/`):** Keep zero-disk retention for submitted tasks and CSV uploads (`<= 2 MB`, `<= 100` rows); keep `/api/triage*`, `/api/queue*`, `/api/health`, `/api/metrics`, and `/api/presets` schemas aligned with `frontend/src/types/api.ts`.
- **Frontend (`frontend/src/`):** Keep strict TypeScript (`tsc && vite build`), live API calls only, and clear empty/loading/error states.
- **Testing:** Run `python scripts/verify_repo.py`, `pytest backend/tests -v`, and `npm run build` in `frontend/` before committing code changes.

## 7. Documentation Synchronization & Git Hygiene
- Maintain equal depth between `docs/id/` and `docs/en/`.
- Verify every relative link and image path before committing; never reference missing screenshot files.
- Use Conventional Commits (`feat(day65): ...`, `docs(day65): ...`, `fix(day65): ...`).
- **Prohibited Actions:** Deleting `models/` or `reports/`, committing raw datasets or `.env` secrets, mocking ONNX inference, or inventing unverified citations/metrics.
