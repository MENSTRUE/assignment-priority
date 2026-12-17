from __future__ import annotations

import csv
import io

from fastapi import APIRouter, File, Form, HTTPException, UploadFile
from fastapi.responses import PlainTextResponse

from app.inference.onnx_priority_classifier import get_classifier
from app.schemas.triage import (
    BatchTriageRequest,
    BatchTriageResponse,
    TriageItemResponse,
    TriageRequest,
)
from app.services.queue_service import queue_service

router = APIRouter(tags=["triage"])


@router.post("/triage", response_model=TriageItemResponse)
def triage_single(req: TriageRequest) -> TriageItemResponse:
    clf = get_classifier()
    pred = clf.predict(
        task=req.task,
        category=req.category,
        deadline_note=req.deadline_note,
        confidence_threshold=req.confidence_threshold,
    )
    entry = queue_service.add(pred)
    return TriageItemResponse(**entry)


@router.post("/triage/batch", response_model=BatchTriageResponse)
def triage_batch(req: BatchTriageRequest) -> BatchTriageResponse:
    clf = get_classifier()
    added = []
    for item in req.items:
        pred = clf.predict(
            task=item.task,
            category=item.category,
            deadline_note=item.deadline_note,
            confidence_threshold=item.confidence_threshold,
        )
        added.append(TriageItemResponse(**queue_service.add(pred)))
    return BatchTriageResponse(count=len(added), items=added)


@router.post("/triage/csv", response_model=BatchTriageResponse)
async def triage_csv_upload(
    file: UploadFile = File(...),
    confidence_threshold: float = Form(default=0.55),
) -> BatchTriageResponse:
    if not file.filename or not file.filename.lower().endswith(".csv"):
        raise HTTPException(status_code=400, detail="Please upload a valid .csv file.")

    raw = await file.read()
    if len(raw) > 2 * 1024 * 1024:
        raise HTTPException(status_code=413, detail="CSV file exceeds 2 MB limit.")

    try:
        decoded = raw.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise HTTPException(status_code=400, detail="CSV must be UTF-8 encoded.") from exc

    reader = csv.DictReader(io.StringIO(decoded))
    if not reader.fieldnames:
        raise HTTPException(status_code=400, detail="CSV header row is missing.")

    cols = {c.lower().strip(): c for c in reader.fieldnames}
    task_col = next((cols[k] for k in ("task", "tasks", "assignment", "title", "description") if k in cols), None)
    cat_col = next((cols[k] for k in ("category", "type", "course", "subject") if k in cols), None)
    due_col = next((cols[k] for k in ("deadline", "due", "due_date", "deadline_note", "note") if k in cols), None)

    if task_col is None:
        raise HTTPException(
            status_code=400,
            detail="CSV must contain a 'Task' (or 'assignment'/'title'/'description') column.",
        )

    clf = get_classifier()
    added = []
    thresh = max(0.20, min(0.95, confidence_threshold))
    for i, row in enumerate(reader):
        if i >= 100:
            break
        task_txt = (row.get(task_col) or "").strip()
        if len(task_txt) < 2:
            continue
        cat_txt = (row.get(cat_col) or "").strip() if cat_col else ""
        due_txt = (row.get(due_col) or "").strip() if due_col else ""
        pred = clf.predict(
            task=task_txt,
            category=cat_txt,
            deadline_note=due_txt,
            confidence_threshold=thresh,
        )
        added.append(TriageItemResponse(**queue_service.add(pred)))

    if not added:
        raise HTTPException(status_code=400, detail="No valid task rows found in CSV.")

    return BatchTriageResponse(count=len(added), items=added)


@router.get("/queue")
def get_queue() -> dict[str, object]:
    items = queue_service.list_sorted()
    counts = {
        "high": sum(1 for i in items if i["priority"] == "high"),
        "medium": sum(1 for i in items if i["priority"] == "medium"),
        "low": sum(1 for i in items if i["priority"] == "low"),
        "completed": sum(1 for i in items if i["completed"]),
    }
    return {"count": len(items), "summary": counts, "items": items}


@router.patch("/queue/{item_id}/toggle", response_model=TriageItemResponse)
def toggle_queue_item(item_id: str) -> TriageItemResponse:
    updated = queue_service.toggle_completed(item_id)
    if updated is None:
        raise HTTPException(status_code=404, detail="Queue item not found.")
    return TriageItemResponse(**updated)


@router.delete("/queue/{item_id}")
def delete_queue_item(item_id: str) -> dict[str, str]:
    if not queue_service.delete_item(item_id):
        raise HTTPException(status_code=404, detail="Queue item not found.")
    return {"status": "deleted"}


@router.delete("/queue")
def clear_queue() -> dict[str, str]:
    queue_service.clear()
    return {"status": "cleared"}


@router.get("/queue/csv", response_class=PlainTextResponse)
def download_queue_csv() -> PlainTextResponse:
    return PlainTextResponse(
        content=queue_service.export_csv(),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=day65_prioritized_study_queue.csv"},
    )
