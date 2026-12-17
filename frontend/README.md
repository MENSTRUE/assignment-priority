# Frontend — Assignment Priority Studio (React + TypeScript + Vite)

## Technology Stack
- React 18, TypeScript (strict mode), Vite 6, `lucide-react`, dark studio CSS (`src/styles/studio.css`).

## UI Architecture
3-column interactive workbench (`src/pages/DashboardPage.tsx`):
- `ControlRail.tsx`: Assignment input form, dynamic encoder category dropdown, optional deadline note, 5 quick presets, `Confidence Guard` slider (`35%–90%`), and batch CSV upload.
- `TriageViewport.tsx`: Active priority decision hero card (`HIGH / MEDIUM / LOW`, urgency score `0–100`), 3-class probability bars, matched TF-IDF signal chips, and interactive **Prioritized Study Queue** (filter pills, completion checkboxes + progress bar, delete, export CSV).
- `TelemetryRail.tsx`: CPU latency breakdown (`ENCODE`, `ONNX`, `POST`), queue priority mix, Held-Out Test KPIs & Per-Class F1, and Validation Macro-F1 comparison.

## Build & Dev Commands (PowerShell)
```powershell
Set-Location frontend
npm install
npm run build      # TypeScript check + production bundle -> frontend/dist/
npm run dev        # Optional dev server on :5173 proxying /api -> :8000
```
