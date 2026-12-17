# Model Card — Assignment Priority (`tabular_mlp_pytorch` ONNX)

- **Model Identity:** `TabularPriorityMLP` (`models/assignment_priority.onnx`, ONNX Opset 17) paired with `models/feature_encoder.json` (`135` features).
- **Intended Use:** Local CPU priority triage (`low`, `medium`, `high`) for short English academic and daily tasks.
- **Input / Output Contract:** `features` (`float32[batch, 135]`) -> `logits` (`float32[batch, 3]`) -> softmax over `["low", "medium", "high"]`.
- **Held-Out Test Performance (`n = 1,497`):** Macro-F1 `0.8742` (`95% CI: 0.8576–0.8927`), Balanced Accuracy `0.9007`, Accuracy `0.9038`.
- **ONNX Parity & Latency:** `max_abs_diff = 2.98e-08`, median ONNX CPU `0.03 ms` (`~0.45 ms` end-to-end in local studio).
- **Bias & Limitations:** Sensitive to out-of-distribution text lengths (long `9–11` word sentences bias toward `HIGH` compared to `2–4` word training titles); lower `low`-class precision (`0.6266`); does not model numeric deadlines.
- **Safety Restrictions:** Personal triage assistant only; not for critical medical, legal, or automated grading decisions.
