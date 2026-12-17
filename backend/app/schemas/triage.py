from __future__ import annotations

from typing import Literal
from pydantic import BaseModel, Field


class TriageRequest(BaseModel):
    task: str = Field(..., min_length=2, max_length=1000, description="Assignment or task description")
    category: str = Field(default="", max_length=120, description="Task category")
    deadline_note: str = Field(default="", max_length=120, description="Optional due date or note")
    confidence_threshold: float = Field(default=0.55, ge=0.20, le=0.95)


class BatchTriageRequest(BaseModel):
    items: list[TriageRequest] = Field(..., min_length=1, max_length=100)


class ProbabilityItem(BaseModel):
    level: str
    probability: float
    percentage: float


class SignalTerm(BaseModel):
    term: str
    weight: float


class LatencyBreakdown(BaseModel):
    encode_ms: float
    onnx_ms: float
    postprocess_ms: float
    total_ms: float


class TriageItemResponse(BaseModel):
    id: str
    timestamp: str
    task: str
    category: str
    matched_category: str
    deadline_note: str
    priority: Literal["low", "medium", "high"]
    priority_label: str
    priority_score: float
    confidence: float
    status: Literal["confident", "review_needed"]
    confidence_threshold: float
    recommended_action: str
    completed: bool
    probabilities: list[ProbabilityItem]
    signal_terms: list[SignalTerm]
    latency: LatencyBreakdown


class BatchTriageResponse(BaseModel):
    count: int
    items: list[TriageItemResponse]


class HealthResponse(BaseModel):
    status: Literal["ok", "degraded"]
    model_ready: bool
    champion_model: str
    n_features: int
    classes: list[str]
    categories: list[str]
    onnx_file: str
    encoder_file: str
