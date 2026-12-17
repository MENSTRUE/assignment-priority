from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any

from app.core.config import METADATA_PATH, REPORTS_DIR


def _read_json(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def _read_csv_rows(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    rows: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            parsed: dict[str, Any] = {}
            for k, v in row.items():
                if v is None:
                    parsed[k] = None
                    continue
                if v.lower() in {"true", "false"}:
                    parsed[k] = v.lower() == "true"
                else:
                    try:
                        parsed[k] = int(v) if v.isdigit() else float(v)
                    except ValueError:
                        parsed[k] = v
            rows.append(parsed)
    return rows


def load_experiment_metrics() -> dict[str, Any]:
    return {
        "metadata": _read_json(METADATA_PATH),
        "dataset_audit": _read_json(REPORTS_DIR / "dataset_audit.json"),
        "validation_selection": _read_json(REPORTS_DIR / "validation_selection.json"),
        "validation_comparison": _read_csv_rows(REPORTS_DIR / "validation_comparison.csv"),
        "test_metrics": _read_json(REPORTS_DIR / "test_metrics.json"),
        "per_class_metrics": _read_csv_rows(REPORTS_DIR / "test_per_class_metrics.csv"),
        "onnx_validation": _read_json(REPORTS_DIR / "onnx_validation.json"),
    }
