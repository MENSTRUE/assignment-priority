import React, { useState } from "react";
import {
  AlertTriangle,
  CheckCircle2,
  CheckSquare,
  Download,
  Flame,
  ListChecks,
  Square,
  Tag,
  Trash2,
} from "lucide-react";
import type { PriorityLevel, TriageItemResponse } from "../types/api";

interface Props {
  active: TriageItemResponse | null;
  queue: TriageItemResponse[];
  error: string | null;
  onSelect: (item: TriageItemResponse) => void;
  onToggleDone: (id: string) => void;
  onDelete: (id: string) => void;
  onClearAll: () => void;
}

export const TriageViewport: React.FC<Props> = ({
  active,
  queue,
  error,
  onSelect,
  onToggleDone,
  onDelete,
  onClearAll,
}) => {
  const [filter, setFilter] = useState<"all" | PriorityLevel>("all");

  const filteredQueue = filter === "all" ? queue : queue.filter((q) => q.priority === filter);
  const completedCount = queue.filter((q) => q.completed).length;
  const progressPct = queue.length > 0 ? Math.round((completedCount / queue.length) * 100) : 0;

  return (
    <main className="center-stage">
      {error && (
        <div className="error-banner">
          <AlertTriangle size={16} />
          <span>{error}</span>
        </div>
      )}

      <section className="panel">
        <div className="panel-header">
          <span>
            <Flame size={14} /> ACTIVE PRIORITY DECISION
          </span>
          {active && (
            <span
              className={`status-pill ${
                active.status === "confident" ? "pill-ok" : "pill-warn"
              }`}
            >
              {active.status === "confident" ? (
                <>
                  <CheckCircle2 size={13} /> CONFIDENT · {(active.confidence * 100).toFixed(1)}%
                </>
              ) : (
                <>
                  <AlertTriangle size={13} /> REVIEW NEEDED · {(active.confidence * 100).toFixed(1)}%
                </>
              )}
            </span>
          )}
        </div>

        {!active ? (
          <div className="empty-state">
            <Flame size={28} />
            <p>
              Enter an assignment or click a Quick Task Preset on the left to predict priority
              (HIGH / MEDIUM / LOW) via ONNX CPU and populate your sorted study queue.
            </p>
          </div>
        ) : (
          <div>
            <div className={`hero-card hero-${active.priority}`}>
              <div className={`prio-badge badge-${active.priority}`}>
                {active.priority.toUpperCase()}
              </div>
              <div className="hero-info">
                <h2>{active.task}</h2>
                <p>
                  <strong>{active.matched_category}</strong>
                  {active.deadline_note ? ` · Due: ${active.deadline_note}` : ""} —{" "}
                  {active.recommended_action}
                </p>
              </div>
              <div className="score-box">
                <span className="score-k">URGENCY</span>
                <span className="score-v">{active.priority_score.toFixed(0)}</span>
              </div>
            </div>

            <div className="prob-grid">
              {active.probabilities.map((p) => (
                <div key={p.level} className="prob-card">
                  <div className="prob-head">
                    <span className={`lvl-txt txt-${p.level}`}>{p.level.toUpperCase()}</span>
                    <span>{p.percentage.toFixed(1)}%</span>
                  </div>
                  <div className="bar-track">
                    <div
                      className={`bar-fill fill-${p.level}`}
                      style={{ width: `${Math.max(2, p.percentage)}%` }}
                    />
                  </div>
                </div>
              ))}
            </div>

            <div className="keywords-section">
              <div className="sub-label">
                <Tag size={12} /> MATCHED TF-IDF SIGNAL TERMS (135-FEATURE ENCODER)
              </div>
              <div className="keyword-chips">
                {active.signal_terms.length === 0 ? (
                  <span className="muted-tag">
                    Predicted primarily from Category & text-length features (no TF-IDF token match).
                  </span>
                ) : (
                  active.signal_terms.map((kw) => (
                    <span key={kw.term} className="kw-chip">
                      {kw.term} <em>{kw.weight.toFixed(2)}</em>
                    </span>
                  ))
                )}
              </div>
            </div>
          </div>
        )}
      </section>

      <section className="panel queue-panel">
        <div className="panel-header">
          <span>
            <ListChecks size={14} /> PRIORITIZED STUDY QUEUE ({queue.length} TASKS · {progressPct}% DONE)
          </span>
          <div className="queue-actions">
            <a href="/api/queue/csv" className="mini-btn" download>
              <Download size={12} /> Export CSV
            </a>
            <button className="mini-btn" onClick={onClearAll} disabled={queue.length === 0}>
              <Trash2 size={12} /> Clear
            </button>
          </div>
        </div>

        <div className="filter-bar">
          {(["all", "high", "medium", "low"] as const).map((lvl) => (
            <button
              key={lvl}
              className={`filter-pill ${filter === lvl ? "filter-active" : ""}`}
              onClick={() => setFilter(lvl)}
            >
              {lvl.toUpperCase()}
            </button>
          ))}
          <div className="progress-wrap">
            <div className="bar-track">
              <div className="bar-fill fill-low" style={{ width: `${progressPct}%` }} />
            </div>
          </div>
        </div>

        {filteredQueue.length === 0 ? (
          <div className="empty-compact">No tasks in this queue view yet.</div>
        ) : (
          <div className="queue-list">
            {filteredQueue.map((item, idx) => (
              <div
                key={item.id}
                className={`queue-row ${active?.id === item.id ? "row-selected" : ""} ${
                  item.completed ? "row-done" : ""
                }`}
                onClick={() => onSelect(item)}
              >
                <button
                  className="check-btn"
                  title="Toggle completed"
                  onClick={(e) => {
                    e.stopPropagation();
                    onToggleDone(item.id);
                  }}
                >
                  {item.completed ? <CheckSquare size={16} className="green" /> : <Square size={16} />}
                </button>
                <span className="rank-num">#{idx + 1}</span>
                <span className={`mini-badge badge-${item.priority}`}>
                  {item.priority.toUpperCase()}
                </span>
                <div className="row-main">
                  <div className="row-task">{item.task}</div>
                  <div className="row-meta">
                    {item.matched_category}
                    {item.deadline_note ? ` · ${item.deadline_note}` : ""} · Score{" "}
                    {item.priority_score.toFixed(0)} · {(item.confidence * 100).toFixed(0)}% conf
                  </div>
                </div>
                <button
                  className="del-btn"
                  title="Delete task"
                  onClick={(e) => {
                    e.stopPropagation();
                    onDelete(item.id);
                  }}
                >
                  <Trash2 size={14} />
                </button>
              </div>
            ))}
          </div>
        )}
      </section>
    </main>
  );
};
