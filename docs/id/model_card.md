# Model Card — Assignment Priority (`tabular_mlp_pytorch` ONNX)

- **Identitas Model:** `TabularPriorityMLP` (`models/assignment_priority.onnx`, ONNX Opset 17) berpasangan dengan `models/feature_encoder.json` (`135` fitur).
- **Tujuan Penggunaan:** Triase prioritas tugas harian/akademik singkat berbahasa Inggris (`low`, `medium`, `high`) secara lokal di CPU.
- **Kontrak Input / Output:** `features` (`float32[batch, 135]`) -> `logits` (`float32[batch, 3]`) -> *softmax* `["low", "medium", "high"]`.
- **Performa Held-Out Test (`n = 1.497`):** Macro-F1 `0,8742` (`95% CI: 0,8576–0,8927`), Balanced Accuracy `0,9007`, Accuracy `0,9038`.
- **Paritas & Latensi ONNX:** `max_abs_diff = 2.98e-08`, median CPU `0,03 ms` (`~0,45 ms` *end-to-end* di aplikasi lokal).
- **Bias & Keterbatasan:** Sensitif terhadap panjang kalimat di luar distribusi latih (`2–4` kata -> kalimat panjang mendorong prediksi ke `HIGH`); *precision* kelas `low` lebih rendah (`0,6266`); tidak membaca kolom tenggat waktu numerik.
- **Batasan Keamanan:** Alat bantu triase pribadi; bukan pengganti keputusan akademik/medis/finansial kritis.
