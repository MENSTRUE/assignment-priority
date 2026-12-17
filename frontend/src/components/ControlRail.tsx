import React, { useRef } from "react";
import { ClipboardList, FileSpreadsheet, Play, RotateCcw, Sliders, Sparkles } from "lucide-react";
import type { TaskPreset } from "../types/api";

interface Props {
  task: string;
  category: string;
  deadlineNote: string;
  confidenceThreshold: number;
  categories: string[];
  presets: TaskPreset[];
  loading: boolean;
  onTaskChange: (v: string) => void;
  onCategoryChange: (v: string) => void;
  onDeadlineChange: (v: string) => void;
  onThresholdChange: (v: number) => void;
  onSelectPreset: (p: TaskPreset) => void;
  onSubmit: () => void;
  onReset: () => void;
  onUploadCsv: (file: File) => void;
}

export const ControlRail: React.FC<Props> = ({
  task,
  category,
  deadlineNote,
  confidenceThreshold,
  categories,
  presets,
  loading,
  onTaskChange,
  onCategoryChange,
  onDeadlineChange,
  onThresholdChange,
  onSelectPreset,
  onSubmit,
  onReset,
  onUploadCsv,
}) => {
  const fileRef = useRef<HTMLInputElement | null>(null);

  return (
    <aside className="rail left-rail">
      <section className="panel">
        <div className="panel-header">
          <span>
            <ClipboardList size={14} /> 1. NEW ASSIGNMENT / TASK
          </span>
        </div>

        <label className="field-label">Task / Assignment Description *</label>
        <textarea
          className="textarea-input"
          rows={4}
          placeholder="e.g., Submit final lab report and prepare calculus exam..."
          value={task}
          onChange={(e) => onTaskChange(e.target.value)}
        />

        <label className="field-label">Category (from Dataset Encoder)</label>
        <select
          className="select-full"
          value={category}
          onChange={(e) => onCategoryChange(e.target.value)}
        >
          {categories.map((c) => (
            <option key={c} value={c}>
              {c}
            </option>
          ))}
        </select>

        <label className="field-label">Deadline / Context Note (Optional)</label>
        <input
          className="text-input"
          type="text"
          placeholder="e.g., Tonight 23:59, This Friday..."
          value={deadlineNote}
          onChange={(e) => onDeadlineChange(e.target.value)}
        />

        <div className="btn-row">
          <button
            className="btn-primary"
            disabled={loading || task.trim().length < 2}
            onClick={onSubmit}
          >
            <Play size={15} /> {loading ? "Scoring..." : "Triage & Add to Queue"}
          </button>
          <button className="btn-icon" title="Reset form" onClick={onReset}>
            <RotateCcw size={15} />
          </button>
        </div>
      </section>

      <section className="panel">
        <div className="panel-header">
          <span>
            <Sparkles size={14} /> 2. QUICK TASK PRESETS
          </span>
        </div>
        <div className="preset-grid">
          {presets.map((p) => (
            <button
              key={p.id}
              className="preset-btn"
              onClick={() => onSelectPreset(p)}
              disabled={loading}
            >
              <span>{p.label}</span>
              <em className="preset-cat">{p.category}</em>
            </button>
          ))}
        </div>
      </section>

      <section className="panel">
        <div className="panel-header">
          <span>
            <Sliders size={14} /> 3. CONFIDENCE GUARD
          </span>
          <span className="accent-val">{Math.round(confidenceThreshold * 100)}%</span>
        </div>
        <input
          type="range"
          min={35}
          max={90}
          step={5}
          value={Math.round(confidenceThreshold * 100)}
          onChange={(e) => onThresholdChange(Number(e.target.value) / 100)}
          className="range-slider"
        />
        <div className="muted-tag" style={{ marginTop: 6 }}>
          Flags predictions below {Math.round(confidenceThreshold * 100)}% as REVIEW NEEDED.
        </div>
      </section>

      <section className="panel">
        <div className="panel-header">
          <span>
            <FileSpreadsheet size={14} /> 4. BATCH CSV TRIAGE
          </span>
        </div>
        <input
          ref={fileRef}
          type="file"
          accept=".csv"
          style={{ display: "none" }}
          onChange={(e) => {
            const f = e.target.files?.[0];
            if (f) {
              onUploadCsv(f);
              e.target.value = "";
            }
          }}
        />
        <button className="upload-box" onClick={() => fileRef.current?.click()} disabled={loading}>
          <FileSpreadsheet size={18} />
          <span>Upload task CSV (Task, Category, Deadline)</span>
        </button>
      </section>
    </aside>
  );
};
