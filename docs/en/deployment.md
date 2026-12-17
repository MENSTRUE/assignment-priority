# Deployment Guide

## 1. Environment Configuration
Copy `.env.example` to `.env` if overriding `HOST`, `PORT`, `MODEL_PATH`, or `ENCODER_PATH`.

## 2. Running Locally / Single-Node
1. Run `npm run build` in `frontend/` to generate `frontend/dist/`.
2. Run `uvicorn app.main:app --host 127.0.0.1 --port 8000` (or bind behind an HTTPS reverse proxy).

## 3. Security & Readiness Checklist
- **Status:** Functional local CPU research prototype.
- **Security:** Tasks and CSV uploads are decoded in RAM with zero disk persistence and capped at `2 MB` / `100` rows. For public deployment, add HTTPS/TLS, restrict CORS origins, and enable rate limiting.
