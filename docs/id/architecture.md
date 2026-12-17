# Arsitektur Sistem

## 1. Diagram Alur Inferensi
```mermaid
flowchart LR
    A[Input Tugas: Deskripsi, Kategori, Tenggat] --> B[FastAPI /api/triage]
    B --> C[feature_encoder.json: 135 Fitur Pure Python + NumPy]
    C --> D[ONNX Runtime CPU: assignment_priority.onnx]
    D --> E[Softmax 3 Kelas + Urgency Score 0-100 + Confidence Guard]
    E --> F[Auto-Sorted Study Queue & CSV Export]
```

## 2. Komponen Utama
- **Backend (`backend/app/`):** FastAPI modular tanpa ketergantungan `torch`/`scikit-learn`, `OnnxPriorityClassifier`, `StudyQueueService` berbasis memori (*zero disk retention*), dan `metrics_service`.
- **Frontend (`frontend/src/`):** React 18 + TypeScript 3-kolom (`ControlRail`, `TriageViewport`, `TelemetryRail`) yang dikompilasi ke `frontend/dist/`.
