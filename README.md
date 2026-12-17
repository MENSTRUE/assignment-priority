# Day 65 — Assignment Priority: Academic & Daily Task Triage Classifier

[![Series](https://img.shields.io/badge/100%20Days%20of%20Projects-Day%2065-10b981)](#1-project-title-dan-identitas-proyek)
[![Model](https://img.shields.io/badge/Champion-PyTorch%20TabularMLP%20(ONNX%20Opset%2017)-0ea5e9)](#20-model-architecture)
[![Test Macro-F1](https://img.shields.io/badge/Held--Out%20Macro--F1-0.8742-10b981)](#25-final-held-out-test-metrics)
[![Test BalAcc](https://img.shields.io/badge/Test%20Balanced%20Acc-90.07%25-38bdf8)](#25-final-held-out-test-metrics)
[![ONNX CPU](https://img.shields.io/badge/ONNX%20CPU-0.03%20ms-6366f1)](#28-model-artifacts-dan-inference-contracts)
[![Docs](https://img.shields.io/badge/Docs-Bahasa%20Indonesia%20%7C%20English-8b5cf6)](#45-references-dan-additional-documentation)

> **Navigasi Dokumentasi Lengkap:** [Dokumentasi Bahasa Indonesia (`docs/id/README.md`)](docs/id/README.md) · [English Documentation (`docs/en/README.md`)](docs/en/README.md) · [Panduan Coding Agent (`AGENTS.md`)](AGENTS.md)

## Live Application Preview — Assignment Priority Studio

![Assignment Priority Studio Live Screenshot](assets/screenshots/live_demo_studio.png)

*Gambar 0 (`assets/screenshots/live_demo_studio.png`): Tangkapan layar aplikasi **Assignment Priority Studio** berjalan lokal di `http://localhost:8000` (`ONNX READY`) — menampilkan triase tugas singkat `Watch TV` sebagai **`LOW` (`99.8%` · `CONFIDENT`, Urgency `0`)** dengan sinyal kata kunci `watch 1.00`, antrean otomatis terurut **Prioritized Study Queue** (`6` tugas; `HIGH 5 | MED 0 | LOW 1`), rincian latensi CPU **`0.45 ms`** (`ENCODE 0.23 ms`, `ONNX 0.14 ms`, `POST 0.08 ms`), metrik *Held-Out Test* (`0.8742` Macro-F1, `90.1%` Bal Acc), serta benchmark **Validation Macro-F1**.*

---

## 1. Project Title dan Identitas Proyek

- **Nama Proyek:** Assignment Priority Studio — Academic & Daily Task Triage Classifier
- **Seri:** 100 Days of Projects (Day 65)
- **Repository GitHub:** `https://github.com/MENSTRUE/assignment-priority.git`
- **Tugas Utama:** Klasifikasi tingkat prioritas tugas (`low`, `medium`, `high`) dari deskripsi tugas dan kategori secara lokal di CPU, disertai skor urgensi (`0–100`), antrean studi terurut (*Prioritized Study Queue*), *batch CSV triage*, dan ekspor CSV tanpa penyimpanan data ke disk.
- **Artefak Inferensi Utama:** `models/feature_encoder.json` (`135` fitur *train-only*: kategori *frequency* + *one-hot*, panjang teks/kata/digit, serta TF-IDF 1–2 gram `128` dimensi) + `models/assignment_priority.onnx` (`tabular_mlp_pytorch`, ONNX Opset 17, `max_abs_diff = 2.98e-08`, latensi median ONNX CPU `0,03 ms`).

## 2. Professional Overview

**Assignment Priority Studio** adalah proyek *NLP/tabular machine learning* dan aplikasi web *full-stack* untuk membantu triase prioritas tugas harian dan akademik. Pipeline mengaudit 3 folder sumber (10 file CSV), memilih `ai_task_priority/daily_life_tasks_10000.csv` (`10.000` tugas berlabel lengkap 3 kelas) sambil mengaudit `task_scheduling_priority` (2 kelas cloud VM) dan `oulad_full_32k_students` secara terpisah, membuang `26` duplikat eksak sebelum *split*, membandingkan 4 kandidat model (`baseline_majority`, `logreg_balanced`, `hist_gbc`, `tabular_mlp_pytorch`), mengekspor champion `tabular_mlp_pytorch` ke **ONNX Runtime CPU**, dan menyajikannya melalui **FastAPI + React/TypeScript**.

## 3. Executive Summary

- **Masalah:** Mahasiswa dan pelajar sering menumpuk tugas kuliah, laporan, kuis, dan aktivitas harian dengan tingkat urgensi yang berbeda sehingga kesulitan menentukan urutan pengerjaan.
- **Solusi:** Klasifikasi prioritas 3 tingkat (`low`, `medium`, `high`) berbasis `feature_encoder.json (135 fitur) + PyTorch TabularMLP -> ONNX CPU` dalam antarmuka 3-kolom dengan antrean studi terurut, *confidence guard*, *batch CSV triage*, dan ekspor CSV (*zero disk retention*).
- **Hasil Kunci Held-Out Test (`n = 1.497`):**
  - **Test Macro-F1 (Primary):** **`0,8742`** (*95% Bootstrap CI:* `0,8576 – 0,8927`).
  - **Test Balanced Accuracy:** **`0,9007` (`90,07%`)**.
  - **Test Accuracy:** **`0,9038` (`90,38%`)**.
  - **Validasi ONNX:** `passed = True`, paritas numerik `max_abs_diff = 2.98e-08` (`< 1e-4`), latensi median ONNX CPU **`0,03 ms`** (`~0,45 ms` *end-to-end* saat uji aplikasi lokal).
- **Temuan Penting Uji Lapangan (*Domain Sensitivity*):** Model dilatih pada deskripsi tugas singkat (`2–4` kata). Saat diuji di aplikasi lokal, input kalimat panjang (`9–11` kata) memicu bias ke kelas `HIGH` akibat sensitivitas fitur `txt__char_len` dan `txt__word_cnt`, sementara input singkat sesuai distribusi latih (misalnya `Watch TV`) terprediksi akurat sebagai `LOW (99,8%)`.

## 4. Real-World Problem Statement

Penumpukan tugas kuliah, tenggat proyek, dan aktivitas harian sering memicu kelelahan mengambil keputusan (*decision fatigue*). Tanpa sistem triase cepat yang menghormati privasi (berjalan lokal tanpa mengirim catatan pribadi ke cloud), daftar tugas mudah berubah menjadi daftar panjang tanpa urutan prioritas yang jelas.

## 5. Target Users dan Use Cases

- **Mahasiswa & Pelajar:** Melakukan triase cepat daftar tugas harian/kuliah menjadi antrean `HIGH -> MEDIUM -> LOW`, menandai progres selesai, dan mengekspor daftar terurut ke CSV.
- **Pengguna Produktivitas Pribadi:** Mengunggah daftar tugas massal (`.csv` hingga 100 baris) untuk pengelompokan urgensi instan di CPU lokal.
- **AI/ML Engineer:** Mempelajari audit multi-sumber lintas domain (tidak mencampur data cloud VM dan tugas manusia), rekonstruksi manual fitur JSON (`135` fitur) tanpa `scikit-learn` di runtime, serta identifikasi *out-of-distribution length shift* saat pengujian aplikasi.

## 6. Objectives dan Research Questions

1. **RQ1 (Domain Purity):** Bagaimana memastikan model prioritas tugas hanya dilatih pada korpus 3-kelas tugas manusia tanpa tercemar data *cloud VM scheduling* (2 kelas) atau log klik VLE?
2. **RQ2 (Model Benchmark):** Apakah `tabular_mlp_pytorch` dengan `StandardScaler` tertanam mampu mengungguli `hist_gbc`, `logreg_balanced`, dan `baseline_majority` pada **Validation Macro-F1**?
3. **RQ3 (Zero-Dependency Inference):** Apakah vektor `135` fitur dapat direkonstruksi murni dari `models/feature_encoder.json` + NumPy dan dieksekusi lewat ONNX Runtime CPU dengan paritas `< 1e-4`?

## 7. Scope dan Non-Goals

- **Dalam Cakupan (*In-Scope*):**
  - Klasifikasi 3 level prioritas (`low`, `medium`, `high`) berdasarkan deskripsi tugas singkat berbahasa Inggris dan kategori.
  - Antrean studi terurut interaktif (filter level, status selesai, hapus item, ekspor CSV) dan *batch CSV triage* (`<= 100` baris, `<= 2 MB`).
- **Di Luar Cakupan (*Non-Goals*):**
  - Penjadwalan kalender otomatis penuh atau sinkronisasi LMS kampus (Google Calendar / Moodle / Canvas).
  - Estimasi durasi pengerjaan aktual per individu.
  - Pelatihan gabungan lintas domain berbeda (`task_scheduling_priority` & `oulad_full_32k_students` diaudit terpisah).

## 8. Before–Now–Next

- **Before (Baseline Awal):** `baseline_majority` hanya meraih `Val Macro-F1 = 0,2666` (`Balanced Acc = 0,3333`) dengan memprediksi seluruh tugas sebagai `medium`.
- **Now (Implementasi Terverifikasi):** Korpus `9.974` tugas unik (`26` duplikat dibuang) dibagi berstrata `70/15/15`; `tabular_mlp_pytorch` terpilih di validasi (`Val Macro-F1 = 0,8707`) dan mencapai `Test Macro-F1 = 0,8742` (`BalAcc = 0,9007`, `Acc = 0,9038`). Model diekspor ke `models/assignment_priority.onnx` (`diff = 2.98e-08`, `0,03 ms` CPU), aplikasi FastAPI + React berjalan lokal di `http://localhost:8000` (`ONNX READY`), serta lulus `verify_repo.py` dan `5/5` uji `pytest`.
- **Next (Prioritas Pengembangan Berikutnya):** Menyesuaikan panjang kalimat *Quick Task Presets* (`backend/app/core/presets.py`) agar sesuai distribusi `2–4` kata, mengevaluasi pelatihan ulang tanpa fitur panjang karakter mentah (atau dengan *clipping* panjang teks) guna menghilangkan bias `HIGH` pada kalimat panjang, serta menambahkan fitur *deadline* terstruktur.

## 9. Current Implementation Status

| Komponen | Status | Bukti Terverifikasi |
|---|---|---|
| Pipeline Eksperimen Kaggle | **Implemented & Verified** | `notebooks/day65_assignment_priority.ipynb`, `reports/test_metrics.json`, `reports/artifact_manifest.json` |
| Encoder JSON & Model ONNX Champion | **Implemented & Verified** | `models/feature_encoder.json`, `models/assignment_priority.onnx` (`passed: true`, `diff: 2.98e-08`, `0,03 ms` CPU) |
| Backend FastAPI Modular + API Tests | **Implemented & Verified** | `backend/app/main.py`, `backend/tests/test_api.py` (`5/5` passed) |
| Script Verifikasi Repository | **Implemented & Verified** | `scripts/verify_repo.py` (`VERIFY PASS`) |
| Frontend Assignment Priority Studio | **Implemented & Verified** | `frontend/src/pages/DashboardPage.tsx`, teruji live di `http://localhost:8000` (`ONNX READY`, `Watch TV -> LOW 99.8%`, `0.45 ms`) |
| Screenshot Live Aplikasi | **Implemented & Verified** | `assets/screenshots/live_demo_studio.png` (disematkan di atas README ini) |
| Dokumentasi Bilingual (`docs/id` & `docs/en`) | **Implemented & Verified** | `README.md` (45 bagian), `AGENTS.md`, README komponen, serta `docs/id/` & `docs/en/` |
| Sinkronisasi Kalender / LMS & Preset Singkat v2 | **Planned (Belum Diimplementasikan)** | Tercatat pada Bagian 39–41 (*Limitations & Roadmap*) |

## 10. Key Features dan Feature Maturity

- **Single Assignment Triage (`Verified`):** Input deskripsi tugas, dropdown kategori dinamis langsung dari `feature_encoder.json`, dan catatan tenggat opsional via `POST /api/triage`.
- **Prioritized Study Queue (`Verified`):** Antrean otomatis terurut (`HIGH -> MEDIUM -> LOW` lalu skor urgensi `0–100`), filter level (`ALL / HIGH / MEDIUM / LOW`), centang selesai (`PATCH /api/queue/{id}/toggle`) dengan *progress bar*, hapus item, dan ekspor CSV (`GET /api/queue/csv`).
- **Explainability & Confidence Guard (`Verified`):** Menampilkan probabilitas 3 kelas, chip *Matched TF-IDF Signal Terms* dari kosakata *train*, serta slider *Confidence Guard* (`35%–90%`, status `CONFIDENT` vs `REVIEW NEEDED`).
- **Batch CSV Triage (`Verified`):** Unggah berkas `.csv` berisi kolom `Task` (plus opsional `Category`, `Deadline`) hingga 100 baris / 2 MB via `POST /api/triage/csv`.
- **Quick Task Presets (`Implemented — Known OOD Bias`):** 5 preset tersedia melalui `GET /api/presets`, namun kalimat preset saat ini (`9–11` kata) lebih panjang dari korpus latih (`2–4` kata) sehingga cenderung memicu prediksi `HIGH` (dijelaskan di Bagian 39).

## 11. System Architecture

```mermaid
flowchart LR
    subgraph Client["Frontend (Assignment Priority Studio — React + TS)"]
        CR["ControlRail: Task Form, Category Select, 5 Presets, Confidence Guard, CSV Upload"]
        TV["TriageViewport: Priority Hero Card, 3-Class Bars, TF-IDF Chips, Sorted Study Queue"]
        TR["TelemetryRail: CPU Latency Breakdown, Queue Mix, Test & Val Benchmarks"]
    end

    subgraph Server["Backend (FastAPI Modular Service)"]
        API["REST API (/api/triage, /api/triage/csv, /api/queue*, /api/metrics, /api/presets)"]
        ENC["feature_encoder.json (135 Train-Only Features via Pure Python + NumPy)"]
        ORT["ONNX Runtime CPU (models/assignment_priority.onnx — Opset 17)"]
        QS["In-Memory StudyQueueService (Auto-Sort + Zero Disk Retention + CSV)"]
    end

    CR -->|JSON / CSV Multipart| API
    API --> ENC --> ORT --> QS
    QS -->|Priority + Urgency Score + Signal Terms + Latency| TV
    QS --> TR
```

## 12. End-to-End Workflow

1. **Audit 3 Folder Sumber (10 File CSV):** Memindai `ai_task_priority`, `task_scheduling_priority`, dan `oulad_full_32k_students`, lalu mencatat seluruh skema di `reports/auxiliary_sources_audit.json`.
2. **Seleksi Korpus 3-Kelas & Deduplikasi:** Memilih `ai_task_priority/daily_life_tasks_10000.csv` (`10.000` baris), menormalkan label (`low`, `medium`, `high`), dan membuang `26` duplikat eksak -> **`9.974` tugas bersih unik**.
3. **Stratified Split (`70/15/15`) & Train-Only Encoding:** Membagi data (`seed = 42`) menjadi Train `6.981` | Val `1.496` | Test `1.497`, mengekstrak `135` fitur khusus pada *train*, dan menyimpannya ke `models/feature_encoder.json`.
4. **Benchmark 4 Model & Champion Selection:** Membandingkan `baseline_majority`, `logreg_balanced`, `hist_gbc`, dan `tabular_mlp_pytorch` pada *Validation Macro-F1*.
5. **Held-Out Test, ONNX Export & Studio Serving:** Mengevaluasi `tabular_mlp_pytorch` sekali di *test set*, mengekspor ke ONNX Opset 17 (`diff = 2.98e-08`, `0,03 ms` CPU), dan menjalankannya via FastAPI + React.

## 13. Dataset Sources dan Provenance

Proyek ini menggunakan bundel input Kaggle `/kaggle/input/datasets/loliwibu/day-65-dataset/day65_assignment_priority` yang memuat 3 folder sumber:

| Folder di Bundel | File & Jumlah Baris | Peran di Proyek | Sumber Hulu Asli & Status Verifikasi |
|---|---|---|---|
| `ai_task_priority` | `daily_life_tasks_10000.csv` (`10.000` baris; `Task`, `Category`, `Priority`) | **Korpus Utama (Dilatih & Dievaluasi)** | **Terverifikasi:** [AI Task Priority Prediction Dataset — `ahsankhan999/ai-task-priority-prediction-dataset` (Kaggle)](https://www.kaggle.com/datasets/ahsankhan999/ai-task-priority-prediction-dataset) |
| `task_scheduling_priority` | `cloud_task_scheduling_dataset.csv` (`1.000`) & `cloud_task_scheduling_dataset_20k.csv` (`20.000`) | **Diaudit Terpisah (Tidak Dilatih — 2 kelas cloud VM)** | **Terverifikasi:** [Cloud Task Scheduling Dataset — `ziya07/cloud-task-scheduling-dataset` (Kaggle)](https://www.kaggle.com/datasets/ziya07/cloud-task-scheduling-dataset) |
| `oulad_full_32k_students` | 7 tabel CSV (`studentVle.csv` 10,65 juta baris, `studentInfo.csv` 32.593 baris, dll.) | **Diaudit Terpisah (Tidak Dilatih — tanpa kolom prioritas)** | **Terverifikasi:** [Open University Learning Analytics Dataset (OULAD)](https://analyse.kmi.open.ac.uk/open_dataset) — Kuzilek, Hlosta & Zdrahal (2017), *Scientific Data* 4:170171. |

- **Penyimpanan Lokal:** Folder `datasets/` **tidak disimpan** di GitHub (diblokir `.gitignore`). Lihat [docs/id/dataset_provenance.md](docs/id/dataset_provenance.md) untuk detail lengkap cara memperoleh kembali data.

## 14. Dataset Licensing dan Attribution

- **OULAD (`oulad_full_32k_students`, sumber audit tambahan):** Dirilis di bawah lisensi **CC BY 4.0** oleh The Open University (Kuzilek et al., 2017).
- **`task_scheduling_priority` (`ziya07/cloud-task-scheduling-dataset`):** Tautan sumber hulu terverifikasi di Kaggle; teks lisensi formal belum dicatat di `reports/dataset_audit.json` sehingga wajib diperiksa langsung di halaman Kaggle tersebut sebelum penggunaan komersial.
- **`ai_task_priority` (`ahsankhan999/ai-task-priority-prediction-dataset`):** Tautan sumber hulu terverifikasi di Kaggle; teks lisensi formal belum dicatat di `reports/dataset_audit.json` sehingga wajib diperiksa langsung di halaman Kaggle tersebut sebelum penggunaan komersial.
- **Kode Proyek ini:** Dilisensikan di bawah **MIT License** ([LICENSE](LICENSE)).

## 15. Dataset Discovery dan Audit

Berdasarkan `reports/dataset_audit.json` dan `reports/auxiliary_sources_audit.json`:
- **Korpus Utama Terpilih:** `ai_task_priority/daily_life_tasks_10000.csv` (`10.000` baris, 3 kolom: `Task`, `Category`, `Priority`).
- **Duplikat Eksak Dibuang:** **`26` baris** -> **`9.974` tugas unik bersih**.
- **Distribusi Kelas Bersih:** `medium` (`6.647` / `66,64%`), `high` (`1.853` / `18,58%`), `low` (`1.474` / `14,78%`).

![Dataset Overview](assets/plots/01_dataset_overview.png)

*Gambar 1 (`assets/plots/01_dataset_overview.png`): Distribusi jumlah tugas pada 3 kelas prioritas (`low`, `medium`, `high`) di seluruh split Train, Validation, dan Test.*

## 16. Label / Class Definitions

Urutan kelas pada `models/model_metadata.json` dan `models/feature_encoder.json`:

| Indeks | Kelas | Jumlah Bersih | Proporsi | Makna Operasional di Studio |
|---:|---|---:|---:|---|
| 0 | `low` | 1.474 | 14,78% | Tugas ringan / rutinitas yang dapat dijadwalkan pada jam energi rendah |
| 1 | `medium` | 6.647 | 66,64% | Tugas reguler harian/mingguan yang dikerjakan setelah blok prioritas tinggi |
| 2 | `high` | 1.853 | 18,58% | Tugas mendesak yang ditempatkan di puncak *Prioritized Study Queue* |

Selain kelas diskrit, backend menghitung skor urgensi kontinu: `priority_score = P(high)*100 + P(medium)*50` untuk pengurutan antrean.

## 17. Data Cleaning dan Preprocessing

1. **Normalisasi Label:** Memetakan variasi string (`low`/`medium`/`high`) ke 3 label kanonik dan membuang baris target kosong.
2. **Pembuangan Kolom Bocor/ID:** Membuang kolom berpola ID/target/skor (`DROP_PATTERNS`), menyisakan kolom fitur `Category` (kategorikal, `<= 40` nilai unik) dan `Task` (teks bebas, `> 40` nilai unik).
3. **Ekstraksi 135 Fitur (*Train-Only Fit*, disimpan di `models/feature_encoder.json`):**
   - `Category`: *frequency encoding* + *one-hot encoding* (karena nilai unik `<= 12`).
   - `Task`: `txt__char_len`, `txt__word_cnt`, `txt__has_digit`, dan `TfidfVectorizer(max_features=128, ngram_range=(1, 2), sublinear_tf=True)`.
   - `StandardScaler` di-fit pada `X_tr` dan ditanam langsung sebagai buffer `mean` dan `scale` di dalam graf `TabularPriorityMLP` (sehingga ikut terekspor ke ONNX).

## 18. Dataset Split dan Sample Distribution

Pembagian berstrata (`70/15/15`, `seed = 42`, `reports/split_summary.csv`):

| Split | `high` | `low` | `medium` | **Total** |
|---|---:|---:|---:|---:|
| **Train (70%)** | 1.297 | 1.032 | 4.652 | **6.981** |
| **Validation (15%)** | 278 | 221 | 997 | **1.496** |
| **Test (15%)** | 278 | 221 | 998 | **1.497** |
| **Total** | **1.853** | **1.474** | **6.647** | **9.974** |

## 19. Duplicate / Leakage Assessment

Berdasarkan `reports/leakage_audit.json`:
- **Deduplikasi Sebelum Split:** `true` — `26` baris duplikat eksak (hash gabungan fitur + label) dibuang sebelum pemisahan data.
- **Train-Only Fit:** Kamus frekuensi kategori, kosakata & IDF TF-IDF (`128` dimensi), serta `StandardScaler` di-fit murni pada `6.981` data train.
- **Disjoint Splits:** Indeks `train`, `val`, dan `test` terverifikasi saling lepas.
- **Keterbatasan Kebocoran:** Deduplikasi eksak tidak mendeteksi tugas yang sangat mirip secara redaksional (*near-duplicates*) atau pola templat sintetik dari dataset sumber.

## 20. Model Architecture

- **Champion (`tabular_mlp_pytorch` — `TabularPriorityMLP`):** Buffer `StandardScaler` tertanam (`(x - mean) / scale`) -> `Linear(135, 128) -> BatchNorm1d -> SiLU -> Dropout(0.25) -> Linear(128, 64) -> BatchNorm1d -> SiLU -> Dropout(0.15) -> Linear(64, 3)`.
- **Pembanding 1 (`hist_gbc`):** `HistGradientBoostingClassifier(max_iter=250, learning_rate=0.05, max_depth=6, min_samples_leaf=20, class_weight="balanced")`.
- **Pembanding 2 (`logreg_balanced`):** `StandardScaler + LogisticRegression(C=1.0, max_iter=1000, class_weight="balanced")`.
- **Baseline (`baseline_majority`):** Selalu memprediksi kelas mayoritas (`medium`).

## 21. Experiment Design dan Baseline

Keempat model dievaluasi pada *validation set* (`n = 1.496`) menggunakan **Validation Macro-F1** sebagai metrik utama (tie-breaker: **Balanced Accuracy**) untuk memastikan kelas minoritas (`low` 14,8% dan `high` 18,6%) tidak tertutup oleh kelas mayoritas (`medium` 66,6%).

## 22. Training Configuration

Berdasarkan `reports/experiment_config.json` (Kaggle `Tesla T4`, Python `3.13.16`, PyTorch `2.11.0+cu130`):
- **Seed:** `42` · **Dimensi Fitur:** `135` (`tfidf_text_dims = 128`)
- **Hyperparameters MLP:** `epochs = 24`, `batch_size = 128`, `AdamW(lr = 1.5e-3, weight_decay = 1e-4)`, dan `CrossEntropyLoss` berbobot invers frekuensi kelas *train*. Checkpoint terbaik dipilih berdasarkan *Validation Macro-F1*.

## 23. Champion Model Selection Logic

Dipilih murni berdasarkan **Validation Macro-F1 tertinggi** (`reports/validation_selection.json`): `tabular_mlp_pytorch` meraih **`0,8707`**, mengungguli `hist_gbc` (`0,8690`), `logreg_balanced` (`0,8512`), dan `baseline_majority` (`0,2666`).

## 24. Validation Metrics

Dari `reports/validation_comparison.csv` (`n = 1.496`):

| Model | Trainable | Val Macro-F1 | Val Balanced Acc | Val Accuracy |
|---|---:|---:|---:|---:|
| **`tabular_mlp_pytorch` (Champion)** | **Ya** | **0,8707** | **0,9049** | **0,8997** |
| `hist_gbc` | Ya | 0,8690 | 0,9029 | 0,9017 |
| `logreg_balanced` | Ya | 0,8512 | 0,9063 | 0,8803 |
| `baseline_majority` | Tidak | 0,2666 | 0,3333 | 0,6664 |

![Learning Curves & Validation Comparison](assets/plots/02_learning_curves.png)

*Gambar 2 (`assets/plots/02_learning_curves.png`): Kurva penurunan training loss `tabular_mlp_pytorch` selama 24 epoch (kiri) dan perbandingan Validation Macro-F1 keempat kandidat model (kanan).*

## 25. Final Held-Out Test Metrics

Dievaluasi **satu kali** pada *held-out test set* (`n = 1.497`) menggunakan `tabular_mlp_pytorch` (`reports/test_metrics.json`):

| Metrik Held-Out Test | Nilai | Catatan / Interval Kepercayaan |
|---|---:|---|
| **Test Macro-F1 (Primary)** | **`0,8742`** | **95% Bootstrap CI (500 resamples): `0,8576 – 0,8927`** |
| **Test Balanced Accuracy** | **`0,9007`** | Rata-rata recall seimbang lintas 3 kelas (`90,07%`) |
| **Test Accuracy** | **`0,9038`** | Akurasi keseluruhan pada `1.497` tugas (`90,38%`) |

![Held-Out Test Evaluation](assets/plots/03_test_evaluation.png)

*Gambar 3 (`assets/plots/03_test_evaluation.png`): Confusion matrix 3x3 pada held-out test set (kiri) dan skor F1 per kelas prioritas untuk champion `tabular_mlp_pytorch` (kanan).*

## 26. Per-Class Metrics dan Confusion Matrix

Berdasarkan `reports/test_per_class_metrics.csv` (`n = 1.497`):

| Kelas Prioritas | Precision | Recall | F1-Score | Support |
|---|---:|---:|---:|---:|
| `low` | 0,6266 | 0,8959 | **0,7374** | 221 |
| `medium` | 0,9721 | 0,9068 | **0,9383** | 998 |
| `high` | 1,0000 | 0,8993 | **0,9470** | 278 |

Matriks konfusi `3x3` tersimpan lengkap di `reports/test_metrics.json` dan 25 kesalahan prediksi berkeyakinan tertinggi tersimpan di `reports/test_errors_top.csv`.

## 27. Error Analysis dan Results Interpretation

- **Presisi Tinggi pada `HIGH` dan `MEDIUM`:** Pada distribusi test in-domain, `high` meraih *precision* `1,0000` (`recall 0,8993`) dan `medium` meraih *precision* `0,9721`.
- **Trade-off Kelas `LOW`:** Penggunaan *class-weighted CrossEntropyLoss* mendorong *recall* kelas minoritas `low` menjadi `0,8959`, namun menurunkan *precision*-nya ke `0,6266` (sebagian tugas `medium` dan `high` terprediksi `low`).
- **Sensitivitas Panjang Teks di Luar Distribusi (Temuan Uji Live):** Model menggunakan fitur `txt__char_len` dan `txt__word_cnt`. Saat menerima deskripsi panjang (`9–11` kata) yang jauh di luar distribusi latih (`2–4` kata), *z-score* ekstrem pada fitur panjang mendorong prediksi ke `HIGH` (`99%+`). Sebaliknya, tugas singkat (`Watch TV`) langsung terprediksi `LOW (99,8%)`.

## 28. Model Artifacts dan Inference Contracts

| Berkas | Format | Peran |
|---|---|---|
| `models/assignment_priority.onnx` | ONNX Opset 17 | Champion `TabularPriorityMLP` dengan `StandardScaler` tertanam (`diff = 2.98e-08`, `0,03 ms` median CPU) |
| `models/feature_encoder.json` | JSON | Parameter encoder `135` fitur (*category maps*, kosakata TF-IDF 128-dim + IDF, daftar kelas) |
| `models/tabular_mlp.pt` | PyTorch `state_dict` | Checkpoint bobot PyTorch `TabularPriorityMLP` |
| `models/hist_gbc.joblib` | Joblib | Artefak model pembanding `HistGradientBoostingClassifier` (`Val Macro-F1 = 0,8690`) |
| `models/logreg_balanced.joblib` | Joblib | Artefak pipeline `StandardScaler + LogisticRegression` (`Val Macro-F1 = 0,8512`) |
| `models/model_metadata.json` | JSON | Metadata proyek, daftar 135 fitur, urutan kelas, dan laporan validasi ONNX |

- **Kontrak Tensor ONNX:** Input `features` (`float32`, `[batch, 135]`) -> Output `logits` (`float32`, `[batch, 3]`) -> *softmax* menghasilkan probabilitas `["low", "medium", "high"]`.

## 29. Backend dan API Capabilities

Backend modular di `backend/app/` (tanpa ketergantungan `scikit-learn` atau `torch` di runtime) menyediakan:
- `GET /api/health` — Status model ONNX, jumlah fitur (`135`), kelas, dan daftar kategori encoder.
- `GET /api/metrics` — Metrik asli dari `reports/` dan `models/model_metadata.json`.
- `GET /api/presets` — Kategori aktif dari encoder dan 5 preset contoh tugas.
- `POST /api/triage` — Triase 1 tugas (`task`, `category`, `deadline_note`, `confidence_threshold`), otomatis masuk ke antrean terurut.
- `POST /api/triage/batch` & `POST /api/triage/csv` — Triase batch JSON atau unggah `.csv` (`<= 2 MB`, `<= 100` baris).
- `GET /api/queue`, `PATCH /api/queue/{id}/toggle`, `DELETE /api/queue/{id}`, `DELETE /api/queue`, `GET /api/queue/csv` — Manajemen antrean studi di RAM & ekspor CSV.

## 30. Frontend dan User Workflow

Antarmuka **Assignment Priority Studio** (`frontend/src/`) menggunakan tata letak 3 kolom:
1. **ControlRail (Kiri):** Form tugas baru + dropdown kategori encoder + catatan tenggat, 5 *Quick Task Presets*, slider *Confidence Guard* (`35%–90%`), dan unggah *Batch CSV*.
2. **TriageViewport (Tengah):** Kartu keputusan prioritas (`HIGH/MEDIUM/LOW` + skor urgensi `0–100`), 3 grafik probabilitas kelas, chip *Matched TF-IDF Signal Terms*, dan **Prioritized Study Queue** interaktif (filter, centang selesai, progress bar, hapus, ekspor CSV).
3. **TelemetryRail (Kanan):** Rincian latensi CPU (`ENCODE`, `ONNX`, `POST`), komposisi antrean (`HIGH / MED / LOW`), KPI *Held-Out Test* & *Per-Class F1*, serta benchmark *Validation Macro-F1*.

*(Tangkapan layar live aplikasi tersimpan di `assets/screenshots/live_demo_studio.png` dan ditampilkan di bagian atas README ini.)*

## 31. Repository Structure Aktual

```text
assignment-priority/
├── README.md
├── AGENTS.md
├── LICENSE
├── .gitignore
├── .env.example
├── notebooks/
│   ├── README.md
│   └── day65_assignment_priority.ipynb
├── models/
│   ├── README.md
│   ├── assignment_priority.onnx
│   ├── feature_encoder.json
│   ├── tabular_mlp.pt
│   ├── hist_gbc.joblib
│   ├── logreg_balanced.joblib
│   └── model_metadata.json
├── reports/
│   ├── README.md
│   └── (artifact_manifest.json, auxiliary_sources_audit.json, dataset_audit.json,
│        experiment_config.json, history_tabular_mlp.csv, leakage_audit.json,
│        onnx_validation.json, split_summary.csv, test_errors_top.csv,
│        test_metrics.json, test_per_class_metrics.csv, validation_comparison.csv,
│        validation_selection.json)
├── assets/
│   ├── README.md
│   ├── plots/ (01_dataset_overview.png, 02_learning_curves.png, 03_test_evaluation.png)
│   ├── diagrams/ (inference_pipeline.mmd)
│   ├── examples/ (.gitkeep)
│   └── screenshots/ (.gitkeep)
├── backend/
│   ├── README.md
│   ├── AGENTS.md
│   ├── requirements.txt
│   ├── app/
│   └── tests/ (test_api.py)
├── frontend/
│   ├── README.md
│   ├── AGENTS.md
│   ├── package.json
│   └── src/
├── docs/
│   ├── README.md
│   ├── id/ (11 berkas dokumentasi Bahasa Indonesia)
│   └── en/ (11 berkas dokumentasi English)
└── scripts/
    ├── README.md
    └── verify_repo.py
```

## 32. Hardware / Software Requirements

- **Inferensi Lokal (Tanpa GPU):** CPU modern, RAM minimal 2 GB, Python `3.10+`, `fastapi`, `uvicorn`, `onnxruntime`, `numpy`, `pydantic`, serta Node.js `18+` untuk build frontend.
- **Pelatihan Ulang Notebook:** GPU NVIDIA (teruji di Kaggle `Tesla T4`), Python `3.13`, PyTorch `2.11+`, `scikit-learn`.

## 33. Installation dan Environment Setup

```powershell
git clone https://github.com/MENSTRUE/assignment-priority.git
Set-Location assignment-priority
pip install -r backend\requirements.txt

Set-Location frontend
npm install
Set-Location ..
```

## 34. How to Run dan Example Commands

```powershell
# 1. Build frontend ke frontend/dist/
Set-Location frontend
npm run build
Set-Location ..

# 2. Jalankan FastAPI + ONNX CPU
$env:PYTHONPATH = "$PWD\backend"
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

Buka **`http://localhost:8000`** di browser, atau uji endpoint lewat PowerShell:

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/health"
```

## 35. End-to-End Testing

```powershell
python scripts\verify_repo.py
$env:PYTHONPATH = "$PWD\backend"
pytest backend\tests -v
```

Seluruh 5 uji API (`test_health_endpoint`, `test_metrics_and_presets_endpoints`, `test_triage_single_task_returns_valid_priority_and_latency`, `test_queue_toggle_and_csv_export`, `test_csv_batch_upload_endpoint`) dan verifikasi `verify_repo.py` telah diuji terhadap model ONNX asli di lingkungan lokal.

## 36. Reproducibility dan Experiment Lineage

Seluruh eksperimen dikunci pada `seed = 42` (`notebooks/day65_assignment_priority.ipynb`) dengan manifest SHA-256 di `reports/artifact_manifest.json`. Panduan verifikasi checksum, backup, dan *disaster recovery* tersedia di [docs/id/reproducibility.md](docs/id/reproducibility.md).

## 37. Deployment Readiness dan Guidance

- **Status:** **Research Prototype / Local CPU Workbench** siap pakai lokal. Belum dilengkapi autentikasi, *rate limiting*, atau penyimpanan basis data permanen. Lihat [docs/id/deployment.md](docs/id/deployment.md).

## 38. Security, Privacy, dan Data Handling

- **Zero Disk Retention:** Deskripsi tugas dan unggahan CSV didekode di memori, tidak ditulis ke disk, dan tidak dikirim ke pihak ketiga.
- **Validasi Input:** Deskripsi dibatasi `2–1.000` karakter, batch JSON maks. `100` item, dan CSV maks. `2 MB` / `100` baris.

## 39. Known Limitations

1. **Sensitivitas Panjang Teks (OOD Bias):** Karena korpus latih (`daily_life_tasks_10000.csv`) berisi judul tugas singkat (`2–4` kata) dan model memakai fitur numerik `txt__char_len` serta `txt__word_cnt`, input kalimat panjang (`> 8` kata, termasuk preset bawaan saat ini) cenderung terdorong ke kelas `HIGH`.
2. **Ketidakseimbangan & Precision Kelas `LOW`:** *Precision* kelas `low` berada di `0,6266` karena *class-weighted loss* memprioritaskan *recall* (`0,8959`).
3. **Tanpa Sinyal Tenggat Waktu Numerik di Model:** Kolom `deadline_note` di UI saat ini bersifat catatan kontekstual antrean, belum menjadi fitur numerik terlatih karena dataset sumber tidak memiliki kolom tanggal tenggat.
4. **Domain Bahasa Inggris:** Teks tugas berbahasa Indonesia berada di luar kosakata TF-IDF latih (`128` fitur).
5. **Teks Lisensi Formal Kaggle Belum Tercatat di JSON Audit:** Seluruh 3 tautan sumber hulu (`ahsankhan999/ai-task-priority-prediction-dataset`, `ziya07/cloud-task-scheduling-dataset`, dan OULAD) sudah terverifikasi, namun teks lisensi resmi kedua dataset Kaggle perlu diperiksa langsung di halaman Kaggle masing-masing sebelum penggunaan komersial.

## 40. Claim Boundaries

- **Terverifikasi:** Klasifikasi 3 kelas pada *held-out test* `daily_life_tasks_10000.csv` (`n = 1.497`: Macro-F1 `0,8742`, BalAcc `0,9007`, Acc `0,9038`), paritas ONNX (`diff = 2.98e-08`, `0,03 ms` CPU), `verify_repo.py`, `5/5` uji `pytest`, serta aplikasi web lokal di `http://localhost:8000`.
- **Tidak Diklaim:** Kesiapan produksi skala kampus, sinkronisasi kalender/LMS otomatis, akurasi pada kalimat deskripsi panjang di luar distribusi `2–4` kata, atau dukungan Bahasa Indonesia.

## 41. Roadmap dan Improvement Priorities

- **P1 (Prioritas Tinggi):** Memperpendek teks `backend/app/core/presets.py` menjadi `2–4` kata agar preset UI langsung merepresentasikan campuran `HIGH`, `MEDIUM`, dan `LOW`, serta melatih ulang model dengan *clipping* atau penghapusan fitur `txt__char_len` untuk menghilangkan bias panjang teks.
- **P2 (Prioritas Menengah):** Melengkapi atribusi URL & lisensi hulu resmi `daily_life_tasks_10000.csv` serta menambahkan fitur *days-to-deadline* yang terkalibrasi.
- **P3 (Prioritas Lanjutan):** Dukungan tugas berbahasa Indonesia–Inggris dan penyimpanan lokal opsional (*localStorage* / SQLite).

## 42. Troubleshooting

- **Semua preset keluar `HIGH` saat diuji:** Itu efek *out-of-distribution* karena preset awal memakai kalimat panjang (`9–11` kata) sedangkan korpus latih berisi judul singkat (`2–4` kata). Uji dengan tugas singkat seperti `Watch TV` atau `Read book` untuk memverifikasi variasi `LOW/MEDIUM/HIGH`.
- **`ModuleNotFoundError: No module named 'app'`:** Jalankan `$env:PYTHONPATH = "$PWD\backend"` sebelum `uvicorn` atau `pytest`.
- **CSV Upload ditolak (`400 Bad Request`):** Pastikan berkas `.csv` ber-encoding UTF-8, `<= 2 MB`, dan memiliki kolom `Task` (atau `assignment`/`title`/`description`).

## 43. FAQ

- **Apakah aplikasi ini membutuhkan GPU atau `torch` saat dijalankan?** Tidak. Backend hanya memakai `onnxruntime` + `numpy` + `models/feature_encoder.json` di CPU biasa (`~0,45 ms` per prediksi).
- **Mengapa `oulad_full_32k_students` dan `task_scheduling_priority` tidak digabungkan ke pelatihan?** Karena keduanya berbeda domain (*log klik LMS* tanpa label prioritas dan *cloud VM scheduling* 2-kelas); menggabungkannya akan merusak validitas tugas manusia 3-kelas.

## 44. License dan Third-Party Attribution

- **Lisensi Kode:** MIT License ([LICENSE](LICENSE)).
- **Atribusi Dataset Audit OULAD:** Open University Learning Analytics Dataset ([https://analyse.kmi.open.ac.uk/open_dataset](https://analyse.kmi.open.ac.uk/open_dataset)), Kuzilek et al. (2017), CC BY 4.0.
- **Atribusi Dataset Audit Cloud Scheduling (`task_scheduling_priority`):** [`ziya07/cloud-task-scheduling-dataset`](https://www.kaggle.com/datasets/ziya07/cloud-task-scheduling-dataset) (Kaggle; periksa lisensi di halaman sumber).
- **Atribusi Dataset Utama (`ai_task_priority` / `daily_life_tasks_10000.csv`):** [`ahsankhan999/ai-task-priority-prediction-dataset`](https://www.kaggle.com/datasets/ahsankhan999/ai-task-priority-prediction-dataset) (Kaggle; periksa lisensi di halaman sumber).

## 45. References dan Additional Documentation

- **Dokumentasi Bilingual Lengkap:**
  - **Bahasa Indonesia (`docs/id/`):** [README](docs/id/README.md) · [Dataset Provenance](docs/id/dataset_provenance.md) · [Methodology](docs/id/methodology.md) · [Experiments](docs/id/experiments.md) · [Model Card](docs/id/model_card.md) · [Evaluation](docs/id/evaluation.md) · [Architecture](docs/id/architecture.md) · [Reproducibility](docs/id/reproducibility.md) · [Deployment](docs/id/deployment.md) · [Limitations](docs/id/limitations.md) · [Troubleshooting](docs/id/troubleshooting.md)
  - **English (`docs/en/`):** [README](docs/en/README.md) · [Dataset Provenance](docs/en/dataset_provenance.md) · [Methodology](docs/en/methodology.md) · [Experiments](docs/en/experiments.md) · [Model Card](docs/en/model_card.md) · [Evaluation](docs/en/evaluation.md) · [Architecture](docs/en/architecture.md) · [Reproducibility](docs/en/reproducibility.md) · [Deployment](docs/en/deployment.md) · [Limitations](docs/en/limitations.md) · [Troubleshooting](docs/en/troubleshooting.md)
