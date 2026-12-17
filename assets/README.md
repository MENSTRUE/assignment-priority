# Assets — Visual Evidence, Screenshots, Plots & Diagrams

| Asset Path | Origin | Description |
|---|---|---|
| `assets/screenshots/live_demo_studio.png` | Live local browser capture (`http://localhost:8000`) | Verified **Assignment Priority Studio** UI (`ONNX READY`, `Watch TV -> LOW 99.8%`, 6-item sorted study queue, `0.45 ms` CPU latency, test & validation telemetry) |
| `assets/plots/01_dataset_overview.png` | Kaggle notebook Cell 3 | Class distribution (`low`, `medium`, `high`) across Train, Validation, and Test splits |
| `assets/plots/02_learning_curves.png` | Kaggle notebook Cell 4 | `tabular_mlp_pytorch` 24-epoch training loss and 4-model Validation Macro-F1 comparison |
| `assets/plots/03_test_evaluation.png` | Kaggle notebook Cell 5 | Held-out test `3x3` confusion matrix and per-class F1 bar chart (`n = 1,497`) |
| `assets/diagrams/inference_pipeline.mmd` | Kaggle notebook Cell 6 | Mermaid diagram of the `feature_encoder.json -> ONNX CPU -> Sorted Study Queue` pipeline |
| `assets/examples/.gitkeep` | Repository scaffold | Placeholder — top test error records are stored in `reports/test_errors_top.csv` |
