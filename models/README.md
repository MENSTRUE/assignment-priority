# Models — Model Registry & Inference Contract

## Artifact Registry

| File | Format | Architecture / Role | Key Verification |
|---|---|---|---|
| `assignment_priority.onnx` | ONNX Opset 17 | Champion `TabularPriorityMLP` (`135 -> 128 -> 64 -> 3`) with embedded `StandardScaler` | `passed = true`, `max_abs_diff = 2.98e-08`, `0.03 ms` median CPU |
| `feature_encoder.json` | JSON | Train-only encoder for all `135` features (`Category` maps, `128`-dim TF-IDF vocab/IDF, `classes`) | Reconstructed in pure Python + NumPy without `scikit-learn` |
| `tabular_mlp.pt` | PyTorch `state_dict` | Source PyTorch weights for `TabularPriorityMLP` | Matches ONNX within `2.98e-08` |
| `hist_gbc.joblib` | Joblib | Comparator `HistGradientBoostingClassifier` (`Val Macro-F1 = 0.8690`) | Saved for reproducibility |
| `logreg_balanced.joblib` | Joblib | Comparator `StandardScaler + LogisticRegression` (`Val Macro-F1 = 0.8512`) | Saved for reproducibility |
| `model_metadata.json` | JSON | Exact class order, `135` feature names, and ONNX export report | Consumed by FastAPI `/api/metrics` |

## Tensor Contract
- Input: `features` (`float32[batch, 135]`) in the exact order listed in `feature_encoder.json["feature_columns"]`.
- Output: `logits` (`float32[batch, 3]`) -> apply softmax -> map indices `0, 1, 2` to `["low", "medium", "high"]`.

## Checksum Verification (PowerShell)
```powershell
Get-FileHash models\assignment_priority.onnx, models\feature_encoder.json, models\tabular_mlp.pt, models\hist_gbc.joblib, models\logreg_balanced.joblib, models\model_metadata.json -Algorithm SHA256
```
Compare output hashes against `reports/artifact_manifest.json`.
