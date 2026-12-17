# Dataset Provenance & Dataset Card — Day 65

## 1. Ringkasan Sumber Data di Bundel Eksperimen
Bundel input Kaggle `/kaggle/input/datasets/loliwibu/day-65-dataset/day65_assignment_priority` memuat 3 folder sumber (10 file CSV):

1. **Korpus Utama Terpilih — `ai_task_priority/daily_life_tasks_10000.csv`**
   - **Volume & Skema:** `10.000` baris, 3 kolom (`Task`, `Category`, `Priority`) dengan 3 kelas lengkap (`low`, `medium`, `high`).
   - **Sumber Hulu Asli (Terverifikasi):** [AI Task Priority Prediction Dataset — `ahsankhan999/ai-task-priority-prediction-dataset` (Kaggle)](https://www.kaggle.com/datasets/ahsankhan999/ai-task-priority-prediction-dataset)
   - **Lisensi:** Teks lisensi formal belum tercatat di `reports/dataset_audit.json`; periksa langsung pada halaman Kaggle di atas.
2. **Sumber Audit Tambahan 1 — `task_scheduling_priority/` (Tidak Dilatih)**
   - **File:** `cloud_task_scheduling_dataset.csv` (`1.000` baris, 9 kolom, 2 kelas) dan `cloud_task_scheduling_dataset_20k.csv` (`20.000` baris, 9 kolom, 2 kelas).
   - **Alasan Pengecualian:** Domain *cloud VM scheduling* dengan hanya 2 kelas prioritas.
   - **Sumber Hulu Asli (Terverifikasi):** [Cloud Task Scheduling Dataset — `ziya07/cloud-task-scheduling-dataset` (Kaggle)](https://www.kaggle.com/datasets/ziya07/cloud-task-scheduling-dataset)
   - **Lisensi:** Teks lisensi formal belum tercatat di `reports/dataset_audit.json`; periksa langsung pada halaman Kaggle di atas.
3. **Sumber Audit Tambahan 2 — `oulad_full_32k_students/` (Tidak Dilatih)**
   - **File:** 7 tabel CSV (`assessments.csv`, `courses.csv`, `studentAssessment.csv`, `studentInfo.csv`, `studentRegistration.csv`, `studentVle.csv` 10,65 juta baris, `vle.csv`).
   - **Sumber Hulu Asli (Terverifikasi):** [Open University Learning Analytics Dataset (OULAD)](https://analyse.kmi.open.ac.uk/open_dataset) — Kuzilek, Hlosta & Zdrahal (2017), *Scientific Data* 4:170171.
   - **Lisensi:** **CC BY 4.0**.
   - **Alasan Pengecualian:** Tidak memiliki kolom target prioritas tugas langsung.

## 2. Audit, Deduplikasi & Pembagian Data Korpus Utama
- **Baris Mentah:** `10.000` tugas -> **Duplikat Eksak Dibuang:** `26` -> **Bersih Unik:** `9.974` tugas.
- **Distribusi Kelas Bersih:** `medium` (`6.647`), `high` (`1.853`), `low` (`1.474`).
- **Stratified Split (`70/15/15`, `seed = 42`):** Train `6.981` | Validation `1.496` | Test `1.497`.

## 3. Penyimpanan & Cara Memperoleh Kembali
- Folder `datasets/` tidak di-commit ke Git (diblokir `.gitignore`).
- Untuk melatih ulang, unduh kembali `daily_life_tasks_10000.csv` (dari sumber Kaggle hulu atau bundel `loliwibu/day-65-dataset`) dan OULAD dari tautan resmi di atas, lalu tempatkan di struktur folder input Kaggle notebook.
