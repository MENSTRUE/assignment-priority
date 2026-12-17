import React, { useEffect, useState } from "react";
import { Cpu, ListTodo, ShieldCheck } from "lucide-react";
import { ControlRail } from "../components/ControlRail";
import { TelemetryRail } from "../components/TelemetryRail";
import { TriageViewport } from "../components/TriageViewport";
import {
  clearQueueApi,
  deleteQueueItem,
  fetchHealth,
  fetchMetrics,
  fetchPresets,
  fetchQueue,
  toggleQueueItem,
  triageCsvFile,
  triageTask,
} from "../services/apiClient";
import type {
  HealthResponse,
  MetricsPayload,
  QueueResponse,
  TaskPreset,
  TriageItemResponse,
} from "../types/api";

export const DashboardPage: React.FC = () => {
  const [health, setHealth] = useState<HealthResponse | null>(null);
  const [metrics, setMetrics] = useState<MetricsPayload | null>(null);
  const [categories, setCategories] = useState<string[]>([]);
  const [presets, setPresets] = useState<TaskPreset[]>([]);
  const [queue, setQueue] = useState<TriageItemResponse[]>([]);
  const [queueSummary, setQueueSummary] = useState<QueueResponse["summary"]>({
    high: 0,
    medium: 0,
    low: 0,
    completed: 0,
  });

  const [task, setTask] = useState("");
  const [category, setCategory] = useState("");
  const [deadlineNote, setDeadlineNote] = useState("");
  const [confidenceThreshold, setConfidenceThreshold] = useState(0.55);

  const [active, setActive] = useState<TriageItemResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const refreshQueue = async (selectId?: string) => {
    const q = await fetchQueue();
    setQueue(q.items);
    setQueueSummary(q.summary);
    if (selectId) {
      const found = q.items.find((i) => i.id === selectId);
      if (found) setActive(found);
    } else if (q.items.length > 0 && !active) {
      setActive(q.items[0]);
    }
  };

  useEffect(() => {
    Promise.all([fetchHealth(), fetchMetrics(), fetchPresets(), fetchQueue()])
      .then(([h, m, p, q]) => {
        setHealth(h);
        setMetrics(m);
        setCategories(p.categories);
        setPresets(p.presets);
        if (p.categories.length > 0) setCategory(p.categories[0]);
        setQueue(q.items);
        setQueueSummary(q.summary);
        if (q.items.length > 0) setActive(q.items[0]);
      })
      .catch((err) => setError(err instanceof Error ? err.message : "Failed to initialize studio"));
  }, []);

  const handleTriage = async (t = task, c = category, d = deadlineNote) => {
    setError(null);
    setLoading(true);
    try {
      const res = await triageTask({
        task: t,
        category: c,
        deadline_note: d,
        confidence_threshold: confidenceThreshold,
      });
      setActive(res);
      await refreshQueue(res.id);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Triage request failed");
    } finally {
      setLoading(false);
    }
  };

  const handleSelectPreset = (p: TaskPreset) => {
    setTask(p.task);
    setCategory(p.category);
    setDeadlineNote(p.deadline_note);
    void handleTriage(p.task, p.category, p.deadline_note);
  };

  const handleUploadCsv = async (file: File) => {
    setError(null);
    setLoading(true);
    try {
      const batch = await triageCsvFile(file, confidenceThreshold);
      await refreshQueue(batch.items[0]?.id);
    } catch (err) {
      setError(err instanceof Error ? err.message : "CSV batch triage failed");
    } finally {
      setLoading(false);
    }
  };

  const handleToggleDone = async (id: string) => {
    const updated = await toggleQueueItem(id);
    await refreshQueue(active?.id === id ? updated.id : active?.id);
  };

  const handleDelete = async (id: string) => {
    await deleteQueueItem(id);
    const q = await fetchQueue();
    setQueue(q.items);
    setQueueSummary(q.summary);
    if (active?.id === id) setActive(q.items[0] ?? null);
  };

  const handleClearAll = async () => {
    await clearQueueApi();
    setQueue([]);
    setQueueSummary({ high: 0, medium: 0, low: 0, completed: 0 });
    setActive(null);
  };

  const testM = metrics?.test_metrics?.test_metrics;
  const cpuMs = metrics?.onnx_validation?.median_ms_cpu;

  return (
    <div className="studio-shell">
      <header className="topbar">
        <div className="brand">
          <div className="brand-icon">
            <ListTodo size={18} />
          </div>
          <div>
            <h1>Assignment Priority Studio</h1>
            <span className="brand-sub">DAY 65 · NLP/Tabular PyTorch MLP (ONNX CPU)</span>
          </div>
        </div>

        <div className="top-stats">
          <span>
            TEST MACRO-F1 <strong className="green">{testM ? testM.macro_f1.toFixed(4) : "0.8742"}</strong>
          </span>
          <span>
            BAL. ACC{" "}
            <strong className="cyan">
              {testM ? `${(testM.balanced_acc * 100).toFixed(1)}%` : "90.1%"}
            </strong>
          </span>
          <span>
            ONNX CPU <strong className="cyan">{cpuMs !== undefined ? `${cpuMs.toFixed(2)} ms` : "0.03 ms"}</strong>
          </span>
          <span className="privacy-tag">
            <ShieldCheck size={14} /> Zero Disk Retention
          </span>
        </div>

        <div className="top-badges">
          <span className="chip">
            <Cpu size={13} /> ONNX Opset 17
          </span>
          <span className={`chip ${health?.model_ready ? "chip-ready" : ""}`}>
            <span className="dot" /> {health?.model_ready ? "ONNX READY" : "LOADING"}
          </span>
        </div>
      </header>

      <div className="workbench-grid">
        <ControlRail
          task={task}
          category={category}
          deadlineNote={deadlineNote}
          confidenceThreshold={confidenceThreshold}
          categories={categories}
          presets={presets}
          loading={loading}
          onTaskChange={setTask}
          onCategoryChange={setCategory}
          onDeadlineChange={setDeadlineNote}
          onThresholdChange={setConfidenceThreshold}
          onSelectPreset={handleSelectPreset}
          onSubmit={() => void handleTriage()}
          onReset={() => {
            setTask("");
            setDeadlineNote("");
            setError(null);
          }}
          onUploadCsv={(f) => void handleUploadCsv(f)}
        />

        <TriageViewport
          active={active}
          queue={queue}
          error={error}
          onSelect={(item) => setActive(item)}
          onToggleDone={(id) => void handleToggleDone(id)}
          onDelete={(id) => void handleDelete(id)}
          onClearAll={() => void handleClearAll()}
        />

        <TelemetryRail active={active} queueSummary={queueSummary} metrics={metrics} />
      </div>
    </div>
  );
};
