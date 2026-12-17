# Metodologi Penelitian & Rekayasa

## 1. Pembersihan Data & Pencegahan Kebocoran
- Memilih korpus 3-kelas tugas manusia (`daily_life_tasks_10000.csv`), menormalkan label target ke `low`/`medium`/`high`, dan membuang `26` baris duplikat eksak sebelum *split*.
- Seluruh parameter encoder di-fit murni pada `6.981` data train.

## 2. Rekayasa 135 Fitur (`models/feature_encoder.json`)
- **Kolom Kategorikal (`Category`):** *Frequency encoding* + *one-hot encoding* (nilai unik `<= 12`).
- **Kolom Teks (`Task`, kardinalitas `> 40`):** `txt__char_len`, `txt__word_cnt`, `txt__has_digit`, dan `TfidfVectorizer(max_features=128, ngram_range=(1, 2), sublinear_tf=True)`.
- **Normalisasi:** `StandardScaler` di-fit pada `X_tr` dan ditanam sebagai buffer `mean`/`scale` di dalam `TabularPriorityMLP`.

## 3. Arsitektur & Pelatihan Model
- **Champion (`tabular_mlp_pytorch`):** `Linear(135, 128) -> BatchNorm1d -> SiLU -> Dropout(0.25) -> Linear(128, 64) -> BatchNorm1d -> SiLU -> Dropout(0.15) -> Linear(64, 3)`.
- **Optimasi:** `AdamW(lr=1.5e-3, weight_decay=1e-4)`, `batch_size=128`, `24` epoch, `CrossEntropyLoss` berbobot invers frekuensi kelas di GPU Kaggle `Tesla T4`.
