from __future__ import annotations

import json
import math
import re
import time
from collections import Counter
from pathlib import Path
from typing import Any

import numpy as np
import onnxruntime as ort

from app.core.config import ENCODER_PATH, METADATA_PATH, MODEL_PATH
from app.core.presets import PRIORITY_GUIDANCE

TOKEN_RE = re.compile(r"(?u)\b\w\w+\b")


def _softmax(logits: np.ndarray) -> np.ndarray:
    shifted = logits - np.max(logits, axis=1, keepdims=True)
    exps = np.exp(shifted)
    return exps / np.sum(exps, axis=1, keepdims=True)


class OnnxPriorityClassifier:
    """Reconstructs the exact 135 train-only features from feature_encoder.json and runs ONNX CPU."""

    def __init__(
        self,
        model_path: Path = MODEL_PATH,
        encoder_path: Path = ENCODER_PATH,
        metadata_path: Path = METADATA_PATH,
    ) -> None:
        self.model_path = Path(model_path)
        self.encoder_path = Path(encoder_path)
        self.metadata_path = Path(metadata_path)

        if not self.model_path.exists():
            raise FileNotFoundError(f"ONNX model not found: {self.model_path}")
        if not self.encoder_path.exists():
            raise FileNotFoundError(f"Feature encoder not found: {self.encoder_path}")

        self.encoder: dict[str, Any] = json.loads(self.encoder_path.read_text(encoding="utf-8"))
        self.feature_columns: list[str] = list(self.encoder["feature_columns"])
        self.cat_cols: list[str] = list(self.encoder.get("cat_cols", []))
        self.text_cols: list[str] = list(self.encoder.get("text_cols", []))
        self.categorical_freq_maps: dict[str, dict[str, float]] = dict(
            self.encoder.get("categorical_freq_maps", {})
        )
        self.tfidf_vocab: dict[str, int] = {
            str(k): int(v) for k, v in self.encoder.get("tfidf_vocab", {}).items()
        }
        self.tfidf_idf: np.ndarray = np.asarray(self.encoder.get("tfidf_idf", []), dtype=np.float64)
        self.classes: list[str] = list(self.encoder.get("classes", ["low", "medium", "high"]))

        # Extract primary category vocabulary for UI dropdown
        self.primary_cat_col: str = self.cat_cols[0] if self.cat_cols else "Category"
        primary_fmap = self.categorical_freq_maps.get(self.primary_cat_col, {})
        self.categories: list[str] = sorted(primary_fmap.keys())
        self._cat_lower_map: dict[str, str] = {c.lower(): c for c in self.categories}

        self.metadata: dict[str, Any] = {}
        if self.metadata_path.exists():
            self.metadata = json.loads(self.metadata_path.read_text(encoding="utf-8"))

        self.champion_model: str = str(self.metadata.get("champion_model", "tabular_mlp_pytorch"))
        self.session = ort.InferenceSession(str(self.model_path), providers=["CPUExecutionProvider"])
        self.input_name: str = self.session.get_inputs()[0].name

    def _match_category(self, raw_category: str) -> str:
        cleaned = raw_category.strip()
        if not cleaned:
            return self.categories[0] if self.categories else "MISSING"
        if cleaned in self.categorical_freq_maps.get(self.primary_cat_col, {}):
            return cleaned
        lowered = cleaned.lower()
        if lowered in self._cat_lower_map:
            return self._cat_lower_map[lowered]
        return cleaned

    def _compute_tfidf(self, text: str) -> tuple[dict[str, float], list[dict[str, Any]]]:
        tokens = TOKEN_RE.findall(text.lower())
        ngrams = list(tokens)
        if len(tokens) >= 2:
            ngrams.extend(f"{tokens[i]} {tokens[i + 1]}" for i in range(len(tokens) - 1))

        counts = Counter(ng for ng in ngrams if ng in self.tfidf_vocab)
        if not counts or len(self.tfidf_idf) == 0:
            return {}, []

        vec = np.zeros(len(self.tfidf_idf), dtype=np.float64)
        for term, cnt in counts.items():
            idx = self.tfidf_vocab[term]
            if 0 <= idx < len(self.tfidf_idf):
                vec[idx] = (1.0 + math.log(float(cnt))) * float(self.tfidf_idf[idx])

        norm = float(np.linalg.norm(vec))
        if norm > 0.0:
            vec /= norm

        term_weights: dict[str, float] = {}
        for term in counts:
            idx = self.tfidf_vocab[term]
            if 0 <= idx < len(vec):
                term_weights[term] = float(vec[idx])

        top_signals = sorted(term_weights.items(), key=lambda kv: kv[1], reverse=True)[:8]
        return term_weights, [{"term": t, "weight": round(w, 4)} for t, w in top_signals]

    def encode_single(self, task: str, category: str) -> tuple[np.ndarray, str, list[dict[str, Any]]]:
        clean_task = re.sub(r"\s+", " ", task).strip()
        matched_cat = self._match_category(category)
        term_weights, signal_terms = self._compute_tfidf(clean_task)

        has_digit = 1.0 if re.search(r"\d", clean_task) else 0.0
        char_len = float(len(clean_task))
        word_cnt = float(len(clean_task.split())) if clean_task else 0.0

        fmap = self.categorical_freq_maps.get(self.primary_cat_col, {})
        cat_freq = float(fmap.get(matched_cat, 0.0))

        feat_vec = np.zeros((1, len(self.feature_columns)), dtype=np.float32)
        oh_prefix = f"cat_oh__{self.primary_cat_col}_"
        freq_col = f"cat__{self.primary_cat_col}_freq"

        for i, col in enumerate(self.feature_columns):
            if col == freq_col:
                feat_vec[0, i] = cat_freq
            elif col.startswith(oh_prefix):
                cat_key = col[len(oh_prefix) :]
                feat_vec[0, i] = 1.0 if matched_cat == cat_key else 0.0
            elif col == "txt__char_len":
                feat_vec[0, i] = char_len
            elif col == "txt__word_cnt":
                feat_vec[0, i] = word_cnt
            elif col == "txt__has_digit":
                feat_vec[0, i] = has_digit
            elif col.startswith("txt_tfidf__"):
                tok = col[len("txt_tfidf__") :]
                feat_vec[0, i] = float(term_weights.get(tok, 0.0))

        feat_vec = np.nan_to_num(feat_vec, nan=0.0, posinf=0.0, neginf=0.0).astype(np.float32)
        return feat_vec, matched_cat, signal_terms

    def predict(
        self,
        task: str,
        category: str = "",
        deadline_note: str = "",
        confidence_threshold: float = 0.55,
    ) -> dict[str, Any]:
        t_start = time.perf_counter()

        t0 = time.perf_counter()
        x_feat, matched_cat, signal_terms = self.encode_single(task, category)
        encode_ms = (time.perf_counter() - t0) * 1000.0

        t1 = time.perf_counter()
        raw_logits = self.session.run(None, {self.input_name: x_feat})[0]
        onnx_ms = (time.perf_counter() - t1) * 1000.0

        t2 = time.perf_counter()
        probs = _softmax(np.asarray(raw_logits, dtype=np.float32))[0]
        prob_map = {self.classes[i]: float(probs[i]) for i in range(len(self.classes))}

        pred_idx = int(np.argmax(probs))
        pred_level = str(self.classes[pred_idx])
        confidence = float(probs[pred_idx])
        status = "confident" if confidence >= confidence_threshold else "review_needed"

        # Continuous 0-100 urgency score for queue sorting
        p_high = prob_map.get("high", 0.0)
        p_med = prob_map.get("medium", 0.0)
        priority_score = round((p_high * 100.0) + (p_med * 50.0), 1)

        # Ordered HIGH -> MEDIUM -> LOW for clean UI display
        ordered_levels = [lvl for lvl in ("high", "medium", "low") if lvl in prob_map]
        probabilities = [
            {
                "level": lvl,
                "probability": round(prob_map[lvl], 6),
                "percentage": round(prob_map[lvl] * 100.0, 2),
            }
            for lvl in ordered_levels
        ]

        guide = PRIORITY_GUIDANCE.get(
            pred_level,
            {"label": pred_level.upper(), "action": "Review and schedule accordingly."},
        )
        postprocess_ms = (time.perf_counter() - t2) * 1000.0
        total_ms = (time.perf_counter() - t_start) * 1000.0

        return {
            "task": task.strip(),
            "category": category.strip() or matched_cat,
            "matched_category": matched_cat,
            "deadline_note": deadline_note.strip(),
            "priority": pred_level,
            "priority_label": guide["label"],
            "priority_score": priority_score,
            "confidence": round(confidence, 6),
            "status": status,
            "confidence_threshold": round(confidence_threshold, 4),
            "recommended_action": guide["action"],
            "completed": False,
            "probabilities": probabilities,
            "signal_terms": signal_terms,
            "latency": {
                "encode_ms": round(encode_ms, 3),
                "onnx_ms": round(onnx_ms, 3),
                "postprocess_ms": round(postprocess_ms, 3),
                "total_ms": round(total_ms, 3),
            },
        }


_classifier_singleton: OnnxPriorityClassifier | None = None


def get_classifier() -> OnnxPriorityClassifier:
    global _classifier_singleton
    if _classifier_singleton is None:
        _classifier_singleton = OnnxPriorityClassifier()
    return _classifier_singleton
