# Backend AGENTS.md — Day 65: Assignment Priority

## Scope
FastAPI modular backend serving `models/feature_encoder.json` (135 train-only features) and `models/assignment_priority.onnx` (`tabular_mlp_pytorch`, Opset 17) on CPU.

## Rules
- Never fabricate priority predictions or bypass `models/assignment_priority.onnx`.
- Reconstruct the exact 135-feature vector defined in `models/feature_encoder.json`.
- Never persist user tasks or uploaded CSVs to disk (in-memory session queue only).
- Run `pytest backend/tests -v` after any backend change.
