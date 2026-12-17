# Eksperimen & Logika Seleksi Champion

## 1. Konfigurasi Eksperimen
- **Lingkungan:** Kaggle `Tesla T4`, Python `3.13.16`, PyTorch `2.11.0+cu130`, `seed = 42`.
- **Kriteria Seleksi:** **Validation Macro-F1** tertinggi (tie-breaker: **Balanced Accuracy**) pada `n = 1.496`.

## 2. Perbandingan 4 Model di Validation Set (`n = 1.496`)

| Model | Val Macro-F1 | Val Balanced Acc | Val Accuracy |
|---|---:|---:|---:|
| **`tabular_mlp_pytorch` (Champion)** | **0,8707** | **0,9049** | **0,8997** |
| `hist_gbc` | 0,8690 | 0,9029 | 0,9017 |
| `logreg_balanced` | 0,8512 | 0,9063 | 0,8803 |
| `baseline_majority` | 0,2666 | 0,3333 | 0,6664 |

## 3. Alasan Pemilihan Champion
`tabular_mlp_pytorch` memenangkan **Validation Macro-F1 (`0,8707`)** secara tipis atas `hist_gbc` (`0,8690`) dan unggul atas `logreg_balanced` (`0,8512`), sekaligus mengekspor `StandardScaler` + jaringan langsung ke satu berkas ONNX Opset 17 ringan (`0,03 ms` CPU).
