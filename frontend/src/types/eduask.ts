export type QualityLabel = "LQ_CLOSE" | "LQ_EDIT" | "HQ";

export interface ModelClassMetrics {
  precision: number;
  recall: number;
  "f1-score": number;
  support: number;
}

export interface ModelSummary {
  accuracy: number;
  precision_macro: number;
  recall_macro: number;
  f1_macro: number;
  precision_weighted: number;
  recall_weighted: number;
  f1_weighted: number;
  roc_auc_macro: number;
  roc_auc_per_class: Record<QualityLabel, number>;
  classification_report: Record<QualityLabel, ModelClassMetrics> & {
    accuracy: number;
    "macro avg": ModelClassMetrics;
    "weighted avg": ModelClassMetrics;
  };
  confusion_matrix: number[][];
  confusion_matrix_pct: number[][];
  num_parameters: number;
  model_size_mb: number;
  train_time_sec: number;
  cpu_latency_ms: number;
  epochs_trained: number;
}

export interface ResultsSummary {
  project_title: string;
  theme: string;
  dataset: string;
  seed: number;
  max_len: number;
  bilstm: ModelSummary;
  distilbert: ModelSummary;
  comparison: {
    test_size: number;
    labels: QualityLabel[];
    winner_model: string;
    f1_macro_diff: number;
    accuracy_diff: number;
    prediction_agreement_rate: number;
    contingency: {
      both_correct: number;
      both_wrong: number;
      distilbert_only_correct: number;
      bilstm_only_correct: number;
    };
    mcnemar_test: {
      chi2_statistic: number;
      p_value: number;
      significant_at_0_05: boolean;
    };
  };
}

export interface EdaStats {
  dataset_name: string;
  kaggle_slug: string;
  kaggle_url: string;
  total_rows: number;
  splits: { train: number; validation: number; test: number };
  class_counts_total: Record<QualityLabel, number>;
  html_leakage_audit_pct: {
    before_cleaning: Record<QualityLabel, number>;
    after_cleaning: Record<QualityLabel, number>;
  };
  word_count_stats: Record<
    QualityLabel,
    { mean: number; median: number; p90: number; max: number }
  >;
  overall_word_count_percentiles: {
    p50: number;
    p75: number;
    p90: number;
    p95: number;
  };
  top_20_tags: { tag: string; count: number }[];
}

export interface EpochHistoryRow {
  epoch: number;
  train_loss: number;
  val_loss: number;
  train_f1_macro: number;
  val_f1_macro: number;
  train_accuracy?: number;
  val_accuracy?: number;
}

export interface LimeFeature {
  word: string;
  weight: number;
}

export interface LimeSampleModelBlock {
  predicted_label: QualityLabel;
  probabilities: Record<QualityLabel, number>;
  top_features_for_predicted: LimeFeature[];
}

export interface LimeSample {
  role: string;
  id: number;
  title: string;
  tags: string;
  body: string;
  combined_text: string;
  true_label: QualityLabel;
  bilstm: LimeSampleModelBlock;
  distilbert: LimeSampleModelBlock;
}

export interface ErrorAnalysisSample {
  category: "distilbert_fixes_bilstm" | "bilstm_fixes_distilbert" | "both_misclassified";
  id: number;
  title: string;
  tags: string;
  body_excerpt: string;
  true_label: QualityLabel;
  bilstm_pred: QualityLabel;
  bilstm_conf: number;
  distilbert_pred: QualityLabel;
  distilbert_conf: number;
}

export interface PredSampleRow {
  Id?: number;
  Title: string;
  Tags: string;
  True_Label: QualityLabel;
  BiLSTM_Pred: QualityLabel;
  DistilBERT_Pred: QualityLabel;
  BiLSTM_Conf?: number;
  DistilBERT_Conf?: number;
  Word_Count?: number;
  [key: string]: unknown;
}

export interface PresetQuestion {
  key: string;
  short_label: string;
  pin_code: string;
  title: string;
  tags: string;
  body: string;
  hint: string;
}

export interface QualityMetaItem {
  code: string;
  rule_ref: string;
  badge: string;
  short_id: string;
  color: string;
  bg: string;
  border: string;
  pin_bg: string;
  bar: string;
  summary: string;
}

export interface FigureItem {
  filename: string;
  src: string;
  title: string;
  category: "EDA" | "Benchmark" | "XAI";
}

export interface StaticArtifactsPayload {
  results: ResultsSummary;
  eda: EdaStats;
  bilstmHistory: EpochHistoryRow[];
  distilbertHistory: EpochHistoryRow[];
  limeSamples: LimeSample[];
  errorSamples: ErrorAnalysisSample[];
  predSample1k: PredSampleRow[];
  presets: PresetQuestion[];
  hqRevisionDemo: {
    title: string;
    tags: string;
    body: string;
    hint: string;
  };
  qualityMeta: Record<QualityLabel, QualityMetaItem>;
  figures: FigureItem[];
}

export interface EngineStatus {
  bilstmReady: boolean;
  distilbertReady: boolean;
  distilbertSource: string | null;
  distilbertError: string | null;
  device: string;
  defaultHfRepo: string;
}

export interface SingleModelPrediction {
  model_key: "bilstm" | "distilbert";
  model_name: string;
  combined_text: string;
  predicted_id: number;
  predicted_label: QualityLabel;
  confidence: number;
  probabilities: Record<QualityLabel, number>;
  latency_ms: number;
}

export interface RubricCheck {
  code: string;
  criterion: string;
  passed: boolean;
  points: number;
  max_points: number;
  advice: string;
}

export interface RubricResult {
  score: number;
  passed_count: number;
  total_checks: number;
  tier: string;
  tier_color: string;
  checks: RubricCheck[];
  word_count: number;
  tag_count: number;
}

export interface PredictResponse {
  reqId: string;
  cleanedText: string;
  predictions: SingleModelPrediction[];
  rubric: RubricResult;
  detectedIndonesian?: boolean;
  translatedUsed?: boolean;
  translatedTitle?: string;
  translatedBody?: string;
  translationNote?: string | null;
  error?: string | null;
}

export interface LimeResponse {
  reqId: string;
  modelKey: "bilstm" | "distilbert";
  modelName: string;
  targetLabel: QualityLabel;
  features: LimeFeature[];
  summaryId: string;
  combinedText: string;
  localPred: number | null;
  intercept: number;
  latencyMs: number;
  error?: string | null;
}

export interface BatchRowResult {
  index: number;
  title: string;
  tags: string;
  predicted_label: QualityLabel;
  confidence: number;
  prob_hq: number;
  prob_lq_edit: number;
  prob_lq_close: number;
}

export interface BatchResponse {
  reqId: string;
  modelName: string;
  totalRows: number;
  distribution: Record<QualityLabel, number>;
  rows: BatchRowResult[];
  csvText: string;
  latencyMs: number;
  error?: string | null;
}

export interface MountResponse {
  reqId: string;
  loaded: boolean;
  source: string | null;
  error?: string | null;
}

export interface ComponentRenderArgs {
  engineStatus: EngineStatus;
  staticData: StaticArtifactsPayload;
  predictResponse: PredictResponse | null;
  limeResponse: LimeResponse | null;
  batchResponse: BatchResponse | null;
  mountResponse: MountResponse | null;
}

export type ComponentAction =
  | {
      action: "predict_only";
      reqId: string;
      title: string;
      body: string;
      tags: string;
      modelMode: "bilstm" | "distilbert" | "both";
      autoTranslate?: boolean;
    }
  | {
      action: "run_lime";
      reqId: string;
      title: string;
      body: string;
      tags: string;
      modelKey: "bilstm" | "distilbert";
      targetLabelId: number;
      numFeatures: number;
      numSamples: number;
      autoTranslate?: boolean;
    }
  | {
      action: "batch_csv";
      reqId: string;
      csvContent: string;
      modelKey: "bilstm" | "distilbert";
    }
  | {
      action: "mount_distilbert";
      reqId: string;
      repoOrPath: string;
    };
