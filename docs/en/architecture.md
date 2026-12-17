# System Architecture

## 1. Inference Data Flow
```mermaid
flowchart LR
    A[Task Input: Description, Category, Deadline] --> B[FastAPI /api/triage]
    B --> C[feature_encoder.json: 135 Features Pure Python + NumPy]
    C --> D[ONNX Runtime CPU: assignment_priority.onnx]
    D --> E[3-Class Softmax + Urgency Score 0-100 + Confidence Guard]
    E --> F[Auto-Sorted Study Queue & CSV Export]
```

## 2. Components
- **Backend (`backend/app/`):** Modular FastAPI service with zero `torch`/`scikit-learn` runtime dependency, `OnnxPriorityClassifier`, in-memory `StudyQueueService` (zero disk retention), and `metrics_service`.
- **Frontend (`frontend/src/`):** React 18 + TypeScript 3-column studio (`ControlRail`, `TriageViewport`, `TelemetryRail`) built to `frontend/dist/`.
