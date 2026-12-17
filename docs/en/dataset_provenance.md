# Dataset Provenance & Dataset Card — Day 65

## 1. Input Bundle & Source Audit
The Kaggle input bundle `/kaggle/input/datasets/loliwibu/day-65-dataset/day65_assignment_priority` contains 3 folders (10 CSV files):

1. **Primary Selected Corpus — `ai_task_priority/daily_life_tasks_10000.csv`**
   - **Volume & Schema:** `10,000` rows, 3 columns (`Task`, `Category`, `Priority`) covering all 3 priority classes (`low`, `medium`, `high`).
   - **Original Upstream Source (Verified):** [AI Task Priority Prediction Dataset — `ahsankhan999/ai-task-priority-prediction-dataset` (Kaggle)](https://www.kaggle.com/datasets/ahsankhan999/ai-task-priority-prediction-dataset)
   - **License:** Formal license text is not recorded in `reports/dataset_audit.json`; inspect directly on the Kaggle dataset page above.
2. **Auxiliary Audited Source 1 — `task_scheduling_priority/` (Excluded from Training)**
   - **Files:** `cloud_task_scheduling_dataset.csv` (`1,000` rows, 9 cols, 2 classes) and `cloud_task_scheduling_dataset_20k.csv` (`20,000` rows, 9 cols, 2 classes).
   - **Exclusion Reason:** Cloud VM scheduling domain with only 2 priority classes.
   - **Original Upstream Source (Verified):** [Cloud Task Scheduling Dataset — `ziya07/cloud-task-scheduling-dataset` (Kaggle)](https://www.kaggle.com/datasets/ziya07/cloud-task-scheduling-dataset)
   - **License:** Formal license text is not recorded in `reports/dataset_audit.json`; inspect directly on the Kaggle dataset page above.
3. **Auxiliary Audited Source 2 — `oulad_full_32k_students/` (Excluded from Training)**
   - **Files:** 7 CSV tables (`assessments.csv`, `courses.csv`, `studentAssessment.csv`, `studentInfo.csv`, `studentRegistration.csv`, `studentVle.csv` 10.65M rows, `vle.csv`).
   - **Original Upstream Source (Verified):** [Open University Learning Analytics Dataset (OULAD)](https://analyse.kmi.open.ac.uk/open_dataset) — Kuzilek, Hlosta & Zdrahal (2017), *Scientific Data* 4:170171.
   - **License:** **CC BY 4.0**.
   - **Exclusion Reason:** Contains no direct task-priority label column.

## 2. Deduplication & Primary Corpus Split
- **Raw Rows:** `10,000` -> **Exact Duplicates Removed:** `26` -> **Clean Unique Tasks:** `9,974`.
- **Clean Class Distribution:** `medium` (`6,647`), `high` (`1,853`), `low` (`1,474`).
- **Stratified Split (`70/15/15`, `seed = 42`):** Train `6,981` | Validation `1,496` | Test `1,497`.

## 3. Storage & Re-Acquisition
- `datasets/` is excluded via `.gitignore` and never committed to Git.
- To retrain, re-acquire `daily_life_tasks_10000.csv` (from its original Kaggle source or bundle `loliwibu/day-65-dataset`) and OULAD from the official link above.
