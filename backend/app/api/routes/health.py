from __future__ import annotations

from fastapi import APIRouter

from app.core.config import ENCODER_PATH, MODEL_PATH
from app.inference.onnx_priority_classifier import get_classifier
from app.schemas.triage import HealthResponse

router = APIRouter(tags=["health"])


@router.get("/health", response_model=HealthResponse)
def health_check() -> HealthResponse:
    clf = get_classifier()
    return HealthResponse(
        status="ok",
        model_ready=True,
        champion_model=clf.champion_model,
        n_features=len(clf.feature_columns),
        classes=clf.classes,
        categories=clf.categories,
        onnx_file=MODEL_PATH.name,
        encoder_file=ENCODER_PATH.name,
    )
