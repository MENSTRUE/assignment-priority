# Research & Engineering Methodology

## 1. Data Cleaning & Leakage Prevention
- Selected the 3-class human-task corpus (`daily_life_tasks_10000.csv`), normalized labels to `low`/`medium`/`high`, and removed `26` exact duplicates strictly before splitting.
- All encoder statistics were fit exclusively on the `6,981` training rows.

## 2. 135-Feature Engineering (`models/feature_encoder.json`)
- **Categorical (`Category`):** Train-only frequency encoding + one-hot encoding (`<= 12` unique values).
- **Text (`Task`, cardinality `> 40`):** `txt__char_len`, `txt__word_cnt`, `txt__has_digit`, and `TfidfVectorizer(max_features=128, ngram_range=(1, 2), sublinear_tf=True)`.
- **Scaling:** `StandardScaler` fit on `X_tr` and embedded as `mean`/`scale` buffers inside `TabularPriorityMLP`.

## 3. Model Architecture & Training
- **Champion (`tabular_mlp_pytorch`):** `Linear(135, 128) -> BatchNorm1d -> SiLU -> Dropout(0.25) -> Linear(128, 64) -> BatchNorm1d -> SiLU -> Dropout(0.15) -> Linear(64, 3)`.
- **Optimization:** `AdamW(lr=1.5e-3, weight_decay=1e-4)`, `batch_size=128`, `24` epochs, inverse-frequency class-weighted `CrossEntropyLoss` on Kaggle `Tesla T4` GPU.
