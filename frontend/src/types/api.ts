export type PriorityLevel = "low" | "medium" | "high";

export interface ProbabilityItem {
  level: PriorityLevel;
  probability: number;
  percentage: number;
}

export interface SignalTerm {
  term: string;
  weight: number;
}

export interface LatencyBreakdown {
  encode_ms: number;
  onnx_ms: number;
  postprocess_ms: number;
  total_ms: number;
}

export interface TriageItemResponse {
  id: string;
  timestamp: string;
  task: string;
  category: string;
  matched_category: string;
  deadline_note: string;
  priority: PriorityLevel;
  priority_label: string;
  priority_score: number;
  confidence: number;
  status: "confident" | "review_needed";
  confidence_threshold: number;
  recommended_action: string;
  completed: boolean;
  probabilities: ProbabilityItem[];
  signal_terms: SignalTerm[];
  latency: LatencyBreakdown;
}

export interface TaskPreset {
  id: string;
  label: string;
  task: string;
  category: string;
  deadline_note: string;
}

export interface HealthResponse {
  status: "ok" | "degraded";
  model_ready: boolean;
  champion_model: string;
  n_features: number;
  classes: string[];
  categories: string[];
  onnx_file: string;
  encoder_file: string;
}

export interface QueueResponse {
  count: number;
  summary: {
    high: number;
    medium: number;
    low: number;
    completed: number;
  };
  items: TriageItemResponse[];
}

export interface ValidationRow {
  model: string;
  is_trainable: boolean;
  macro_f1: number;
  balanced_acc: number;
  accuracy: number;
}

export interface PerClassRow {
  priority_class: string;
  precision: number;
  recall: number;
  f1: number;
  support: number;
}

export interface MetricsPayload {
  validation_comparison: ValidationRow[];
  test_metrics?: {
    n_test?: number;
    champion_model?: string;
    test_metrics?: {
      macro_f1: number;
      balanced_acc: number;
      accuracy: number;
    };
  };
  per_class_metrics: PerClassRow[];
  onnx_validation?: {
    median_ms_cpu?: number;
    max_abs_diff?: number;
    passed?: boolean;
  };
}
