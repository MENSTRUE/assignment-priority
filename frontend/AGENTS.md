# Frontend AGENTS.md — Day 65: Assignment Priority Studio

## Scope
React 18 + TypeScript + Vite 3-column interactive task triage studio (`ControlRail`, `TriageViewport`, `TelemetryRail`) backed exclusively by live FastAPI + ONNX CPU endpoints.

## Rules
- Never mock priority classifications; always invoke `/api/triage` or `/api/triage/csv`.
- Build with `npm run build` before serving via FastAPI at `http://localhost:8000`.
