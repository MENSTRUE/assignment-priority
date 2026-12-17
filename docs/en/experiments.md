# Experiments & Champion Selection

## 1. Experimental Setup
- **Environment:** Kaggle `Tesla T4` GPU, Python `3.13.16`, PyTorch `2.11.0+cu130`, `seed = 42`.
- **Selection Criterion:** Highest **Validation Macro-F1** (tie-breaker: **Balanced Accuracy**) on `n = 1,496`.

## 2. Validation Comparison (`n = 1,496`)

| Model | Val Macro-F1 | Val Balanced Acc | Val Accuracy |
|---|---:|---:|---:|
| **`tabular_mlp_pytorch` (Champion)** | **0.8707** | **0.9049** | **0.8997** |
| `hist_gbc` | 0.8690 | 0.9029 | 0.9017 |
| `logreg_balanced` | 0.8512 | 0.9063 | 0.8803 |
| `baseline_majority` | 0.2666 | 0.3333 | 0.6664 |

## 3. Selection Rationale
`tabular_mlp_pytorch` achieved the highest **Validation Macro-F1 (`0.8707`)**, edging out `hist_gbc` (`0.8690`) and `logreg_balanced` (`0.8512`), while exporting both feature scaling and MLP weights into a single lightweight ONNX Opset 17 graph (`0.03 ms` CPU).
