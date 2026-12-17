# Held-Out Evaluation & Error Analysis

## 1. Held-Out Test Summary (`n = 1,497`)
- **Macro-F1:** **`0.8742`** (*95% Bootstrap CI:* `0.8576 – 0.8927`)
- **Balanced Accuracy:** **`0.9007`** (`90.07%`)
- **Accuracy:** **`0.9038`** (`90.38%`)

## 2. Per-Class Performance
- **`high` (`support = 278`):** Precision `1.0000`, Recall `0.8993`, **F1 `0.9470`**
- **`medium` (`support = 998`):** Precision `0.9721`, Recall `0.9068`, **F1 `0.9383`**
- **`low` (`support = 221`):** Precision `0.6266`, Recall `0.8959`, **F1 `0.7374`**

## 3. Interpretation & Live Testing Findings
On in-domain short tasks (`2–4` words), class separation is strong (`BalAcc > 90%`), with the main trade-off being `low`-class false positives from class weighting. Live local testing revealed that long `9–11` word descriptions create extreme `txt__char_len` and `txt__word_cnt` z-scores that bias predictions toward `HIGH`, whereas short tasks (`Watch TV`) predict `LOW (99.8%)` accurately. Top 25 high-confidence test errors are logged in `reports/test_errors_top.csv`.
