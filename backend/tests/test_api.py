from __future__ import annotations

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_endpoint() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    body = res.json()
    assert body["status"] == "ok"
    assert body["model_ready"] is True
    assert body["n_features"] == 135
    assert set(body["classes"]) == {"low", "medium", "high"}


def test_metrics_and_presets_endpoints() -> None:
    m = client.get("/api/metrics")
    assert m.status_code == 200
    m_data = m.json()
    assert m_data["test_metrics"]["champion_model"] == "tabular_mlp_pytorch"
    assert len(m_data["validation_comparison"]) >= 4

    p = client.get("/api/presets")
    assert p.status_code == 200
    assert len(p.json()["presets"]) >= 5
    assert len(p.json()["categories"]) >= 1


def test_triage_single_task_returns_valid_priority_and_latency() -> None:
    client.delete("/api/queue")
    presets = client.get("/api/presets").json()["presets"]
    sample = presets[0]
    res = client.post(
        "/api/triage",
        json={
            "task": sample["task"],
            "category": sample["category"],
            "deadline_note": sample["deadline_note"],
            "confidence_threshold": 0.50,
        },
    )
    assert res.status_code == 200
    data = res.json()
    assert data["priority"] in {"low", "medium", "high"}
    assert 0.0 <= data["priority_score"] <= 100.0
    assert len(data["probabilities"]) == 3
    assert data["latency"]["total_ms"] >= 0


def test_queue_toggle_and_csv_export() -> None:
    client.delete("/api/queue")
    r1 = client.post(
        "/api/triage",
        json={"task": "Pay urgent bill today", "category": "", "deadline_note": "Today"},
    ).json()
    r2 = client.post(
        "/api/triage",
        json={"task": "Organize desk when free", "category": "", "deadline_note": "Weekend"},
    ).json()

    toggled = client.patch(f"/api/queue/{r1['id']}/toggle")
    assert toggled.status_code == 200
    assert toggled.json()["completed"] is True

    q = client.get("/api/queue").json()
    assert q["count"] == 2
    assert q["summary"]["completed"] == 1

    csv_res = client.get("/api/queue/csv")
    assert csv_res.status_code == 200
    assert "priority_score" in csv_res.text
    assert len(csv_res.text.strip().splitlines()) == 3

    del_res = client.delete(f"/api/queue/{r2['id']}")
    assert del_res.status_code == 200


def test_csv_batch_upload_endpoint() -> None:
    client.delete("/api/queue")
    csv_body = "Task,Category,Deadline\nSubmit final exam report,Work,Tonight\nClean bookshelf,Personal,Sunday\n"
    res = client.post(
        "/api/triage/csv",
        files={"file": ("tasks.csv", csv_body.encode("utf-8"), "text/csv")},
        data={"confidence_threshold": "0.50"},
    )
    assert res.status_code == 200
    assert res.json()["count"] == 2
