# Scientific integrity for ML and data dashboards

A well-styled dashboard that reports the wrong number is worse than a plain one. Before drawing any metric, chart or delta, answer the questions below in code, and show the answers on the page. The archetypes in `ml-dashboard-archetypes.md` describe the layout; this file decides whether the numbers are allowed on it.

## Every metric needs a provenance line

Show, near the number (subtitle, tooltip or footer): **model version**, **dataset name and version/hash**, **split**, **n samples**, **evaluation date**, **threshold** (for classifiers), and **how it was computed** (macro/micro/weighted). If any of these is unknown, say "not recorded" instead of omitting it. A delta without a stated baseline is not allowed.

## Checklist

| Topic | Rule | How it shows up in the UI |
| --- | --- | --- |
| Split discipline | Train, validation and test are disjoint by the right unit (user, patient, session, time), not just by row. Test is used once for the final report; threshold and model choice use validation. | Label the split on every card. Never present validation numbers as "test". |
| Leakage | Fit scalers, imputers, encoders, vocabularies and feature selection on train only, inside the same pipeline you serve. Check duplicates and near-duplicates across splits. Time-based data: split by time, never shuffle. | A "data checks" panel: split sizes, duplicate overlap count, time range per split. |
| Reproducibility | Record seed, library versions, preprocessing code hash, dataset hash and config with each run; a metric must be re-computable from them. | Run detail page shows these fields with a copy button. |
| Version compatibility | Model, preprocessing and label map are one versioned bundle. Refuse to score with a mismatched dataset/schema version. | Banner when versions differ; disable the compare action. |
| Baselines and fair comparison | Compare models on the **same samples**, same preprocessing, same metric definition and threshold policy. Include a trivial baseline (majority class, last value, previous model). Do not compare a validation number to a test number. | Deltas say "vs <baseline name> on the same N <split> samples". Hide the delta if no real baseline exists. |
| Threshold selection | Choose the operating point on validation for a stated goal (precision at recall, cost, F-beta), then report test at that fixed threshold. Show the threshold. | Threshold slider updates precision/recall/confusion matrix together, from the same predictions. |
| Class imbalance | Report prevalence. Accuracy alone is misleading; add per-class precision/recall, balanced accuracy, PR-AUC (preferred over ROC-AUC when positives are rare). | Per-class table with support; a prevalence line next to accuracy. |
| Calibration | If probabilities are shown or used for decisions, show a reliability diagram and a calibration error (ECE or Brier) alongside discrimination (AUC). | Reliability chart with a diagonal and bin counts. |
| Uncertainty | Point estimates are not enough for small n or close comparisons: bootstrap confidence intervals (resample test samples, 1,000+ times) or repeated-seed spread. | "92.8% (95% CI 90.7-94.6)"; draw error bars; call differences within overlap "not distinguishable". |
| Aggregation | State macro vs micro vs weighted. Average rates by recomputing from pooled counts or by a stated weighting, not by averaging averages over unequal groups. | Metric label includes the averaging. |
| Slices | Report key slices (class, segment, region, time window) and warn on slices with small n. Overall numbers can hide a failing subgroup. | Slice table sorted by gap to overall, with n and CI. |
| Drift and monitoring | Define reference window and current window, the statistic (PSI, KS, JS divergence, or a performance metric once labels arrive), minimum sample size, and alert threshold. Label delay is real: input drift is a proxy, not accuracy. | Chart of the statistic over time with the threshold line and window sizes. |
| Missing and failed items | "Not computed" is not zero. Show counts of skipped, failed and filtered rows. | Dash for missing; a footer with excluded counts. |
| Simulated or demo data | Anything synthetic is labeled as such on the page, including charts. | A persistent "Demo data" banner (see `assets/examples/ml_dashboard.py`). |

## Compute from predictions, not from formulas

Confusion matrix, ROC/PR curves, calibration and metrics must all come from the same stored arrays (`y_true`, `y_score` or `y_prob`, `y_pred`) for the chosen split and threshold. Do not draw an idealized curve from a parameter and print an AUC next to it, and do not hard-code a matrix next to a separately computed metric. With scikit-learn available use `sklearn.metrics` (`roc_curve`, `auc`, `precision_recall_curve`, `confusion_matrix`, `brier_score_loss`, `calibration_curve`); without it, the dependency-free helpers in `assets/examples/ml_dashboard.py` were cross-checked against scikit-learn for micro-averaged ROC-AUC and the confusion matrix.

## Minimum data contract for an evaluation page

```text
run: id, model_name, model_version, created_at, code_hash, seed, library_versions
dataset: name, version_or_hash, split, n, time_range, class_counts
predictions: y_true, y_score/y_prob, y_pred (stored or re-derivable), threshold
baseline: model/version evaluated on the same samples (or null: then no deltas are drawn)
```

If the app cannot supply a field, the page shows "not recorded" for it; it does not guess.
