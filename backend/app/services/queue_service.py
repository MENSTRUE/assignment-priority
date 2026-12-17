from __future__ import annotations

import csv
import io
import uuid
from datetime import datetime, timezone
from typing import Any

PRIORITY_RANK = {"high": 0, "medium": 1, "low": 2}


class StudyQueueService:
    """In-memory prioritized study queue (zero disk persistence)."""

    def __init__(self, max_items: int = 250) -> None:
        self._items: list[dict[str, Any]] = []
        self._max_items = max_items

    def _sort_key(self, item: dict[str, Any]) -> tuple[int, int, float]:
        return (
            1 if item.get("completed") else 0,
            PRIORITY_RANK.get(item.get("priority", "low"), 2),
            -float(item.get("priority_score", 0.0)),
        )

    def add(self, prediction: dict[str, Any]) -> dict[str, Any]:
        entry = {
            "id": uuid.uuid4().hex[:10],
            "timestamp": datetime.now(timezone.utc).strftime("%H:%M:%S"),
            **prediction,
        }
        self._items.append(entry)
        self._items.sort(key=self._sort_key)
        if len(self._items) > self._max_items:
            self._items = self._items[: self._max_items]
        return entry

    def list_sorted(self) -> list[dict[str, Any]]:
        self._items.sort(key=self._sort_key)
        return list(self._items)

    def toggle_completed(self, item_id: str) -> dict[str, Any] | None:
        for item in self._items:
            if item["id"] == item_id:
                item["completed"] = not bool(item["completed"])
                self._items.sort(key=self._sort_key)
                return item
        return None

    def delete_item(self, item_id: str) -> bool:
        before = len(self._items)
        self._items = [it for it in self._items if it["id"] != item_id]
        return len(self._items) < before

    def clear(self) -> None:
        self._items.clear()

    def export_csv(self) -> str:
        buf = io.StringIO()
        writer = csv.writer(buf)
        writer.writerow(
            [
                "rank",
                "id",
                "completed",
                "priority",
                "priority_score",
                "confidence_pct",
                "status",
                "category",
                "deadline_note",
                "task",
                "total_latency_ms",
            ]
        )
        for rank, item in enumerate(self.list_sorted(), start=1):
            writer.writerow(
                [
                    rank,
                    item["id"],
                    item["completed"],
                    item["priority"].upper(),
                    item["priority_score"],
                    round(float(item["confidence"]) * 100.0, 2),
                    item["status"],
                    item["matched_category"],
                    item["deadline_note"],
                    item["task"],
                    item["latency"]["total_ms"],
                ]
            )
        return buf.getvalue()


queue_service = StudyQueueService()
