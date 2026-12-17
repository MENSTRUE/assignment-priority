from __future__ import annotations

import os
from pathlib import Path


def _resolve_repo_root() -> Path:
    return Path(__file__).resolve().parents[3]


REPO_ROOT: Path = _resolve_repo_root()
MODELS_DIR: Path = REPO_ROOT / "models"
REPORTS_DIR: Path = REPO_ROOT / "reports"
FRONTEND_DIST_DIR: Path = REPO_ROOT / "frontend" / "dist"

MODEL_PATH: Path = Path(os.getenv("MODEL_PATH", str(MODELS_DIR / "assignment_priority.onnx")))
if not MODEL_PATH.is_absolute():
    MODEL_PATH = REPO_ROOT / MODEL_PATH

ENCODER_PATH: Path = Path(os.getenv("ENCODER_PATH", str(MODELS_DIR / "feature_encoder.json")))
if not ENCODER_PATH.is_absolute():
    ENCODER_PATH = REPO_ROOT / ENCODER_PATH

METADATA_PATH: Path = Path(os.getenv("METADATA_PATH", str(MODELS_DIR / "model_metadata.json")))
if not METADATA_PATH.is_absolute():
    METADATA_PATH = REPO_ROOT / METADATA_PATH

APP_NAME: str = os.getenv("APP_NAME", "Assignment Priority Studio")
APP_VERSION: str = "1.0.0"
