# Evaluasi Held-Out Test & Analisis Galat

## 1. Ringkasan Metrik Held-Out Test (`n = 1.497`)
- **Macro-F1:** **`0,8742`** (*95% Bootstrap CI:* `0,8576 – 0,8927`)
- **Balanced Accuracy:** **`0,9007`** (`90,07%`)
- **Accuracy:** **`0,9038`** (`90,38%`)

## 2. Performa Per Kelas
- **`high` (`support = 278`):** Precision `1,0000`, Recall `0,8993`, **F1 `0,9470`**
- **`medium` (`support = 998`):** Precision `0,9721`, Recall `0,9068`, **F1 `0,9383`**
- **`low` (`support = 221`):** Precision `0,6266`, Recall `0,8959`, **F1 `0,7374`**

## 3. Interpretasi & Temuan Uji Live
Pada data in-domain (`2–4` kata), pemisahan 3 kelas sangat kuat (`BalAcc > 90%`), dengan *trade-off* utama berupa *false positive* kelas `low` akibat bobot kelas. Namun saat pengujian lokal dengan deskripsi kalimat panjang (`9–11` kata), fitur `txt__char_len` dan `txt__word_cnt` mengalami *OOD shift* yang menyebabkan bias ke `HIGH`. Daftar 25 galat test berkeyakinan tertinggi tersedia di `reports/test_errors_top.csv`.
