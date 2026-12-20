# Research-Integrity and Consistency Audit Report

**Manuscript:** *Multimodal Invoice Information Extraction via Visual Pre-Processing, Spatial Anchoring, Parameter-Efficient Vision-Language Modeling, and Symbolic Verification*  
**Authors:** Emon Hossain, Md. Nasim Hossain, and Lamia Akter  
**Experimental Source Run:** Official Kaggle `TRAIN_FULL` output (`timestamp: 2026-11-28T15:46:47`, `n=347`: 253 In-Sample, 94 Out-of-Sample)

---

## 1. Critical Revision Compliance Verification

| Revision Requirement | Status | Verification Detail |
| :--- | :---: | :--- |
| **1. Authoritative Methodology (`methodology_wang_style.png`)** | **PASS** | `methodology_wang_style.png` is used verbatim as **Fig. 1**. Section III follows its exact three-phase structure: Phase 1 Image Pre-processing, Phase 2 Multimodal VLM Pipeline (Spatial Anchoring [Method 1] + VLM Extraction [Method 2]), and Phase 3 Post-processing (Symbolic Arithmetic Audit [Method 3] + Targeted Visual Patch Re-Query Loop + ISO 8601 Validation + Validated JSON). |
| **2. Abstract Free of Numerical Scores** | **PASS** | Rewritten completely from scratch with zero F1 values, percentages, accuracy scores, MAE/CER/p-values, or experimental result lists. |
| **3. Introduction Rewritten from Scratch** | **PASS** | Rebuilt around `[1]`–`[5]` + `[6]`–`[14]` covering enterprise background, layout/visual challenges, critical paradigm limitations, VLM developments, research gap, proposed three-phase framework, objectives, and contributions. |
| **4. Clickable Links on All References** | **PASS** | All 14 references (`[1]`–`[14]`) carry verified clickable DOI/official URLs in `references.bib`, `main.tex`, `paper_ieee_two_column.pdf` (PDF URI annotations), and `paper_editable.docx` (OOXML `<w:hyperlink>`). |
| **5. Zero Imaginary Results or Figures** | **PASS** | All custom/redrawn diagrams were deleted. `output/final_paper/figures/` contains strictly verbatim `methodology_wang_style.png` plus the 13 unmodified original Kaggle visualizations from `/output/visualizations/` (`fig1`–`fig13`). |
| **6. Authentic Data Traceability** | **PASS** | Every reported metric, table cell, p-value, confidence interval, confusion matrix count, and qualitative example traces directly to `/output/metrics/` and `/output/logs/training_history.json`. |
| **7. Genuine Two-Column Layout** | **PASS** | Verified programmatically via PyMuPDF column coordinates on all pages of `paper_ieee_two_column.pdf` and via OOXML `w:cols` in `paper_editable.docx`. |

---

## 2. Numerical Traceability Matrix Against `/output`

| Metric / Result Reported in Paper | Exact Reported Value | Verified Source File in `/output` |
| :--- | :--- | :--- |
| Dataset splits (Train / Val / In / Out) | `532 / 94 / 253 / 94` (total `973`) | `metrics/dataset_split_summary.csv` |
| LoRA trainable parameters | `37,152,768 / 3,791,775,744` (`0.98%`) | `research_outputs/experiment_configuration.json` |
| Multi-epoch train loss (Ep 1→4) | `0.0909 → 0.0335 → 0.0154 → 0.0078` | `logs/training_history.json` |
| Multi-epoch val loss (Ep 1→4) | `0.0414 → 0.0365 (Best) → 0.0388 → 0.0431` | `logs/training_history.json` |
| Cond A (Raw Base) Comb F1 [95% CI] | `0.9250 [0.9105, 0.9395]`, EM `0.7889`, CER `0.0639` | `metrics/condition_comparison.csv`, `confidence_intervals.csv` |
| Abl B0 (+Pre-Proc) Comb F1 [95% CI] | `0.9366 [0.9236, 0.9488]`, EM `0.8019`, CER `0.0510` | `metrics/condition_comparison.csv`, `confidence_intervals.csv` |
| Cond B (+Spatial Base) Comb F1 [95% CI] | `0.9179 [0.9027, 0.9337]`, EM `0.7464`, RMSE `49.41` | `metrics/condition_comparison.csv`, `overall_metrics.csv` |
| Cond C (+LoRA FT) Comb F1 [95% CI] | `0.9640 [0.9532, 0.9733]`, EM `0.8401`, MAE `0.080` | `metrics/condition_comparison.csv`, `overall_metrics.csv` |
| Cond D (Full Pipeline) Comb F1 [95% CI] | `0.9647 [0.9546, 0.9741]`, In `0.9802`, Out `0.9229`, Gap `0.0574` | `metrics/condition_comparison.csv`, `confidence_intervals.csv` |
| Paired tests: Cond B vs C (LoRA) | Comb McNemar `χ²=41.07, p<1e-6 (8/63)`; Out exact `p=0.00635 (1/11)` | `metrics/statistical_tests.csv` |
| Paired tests: Cond A vs D (Full) | Comb McNemar `p=0.000191 (26/62)`; Wilcoxon `p<1e-6` | `metrics/statistical_tests.csv` |
| Phase 3 Symbolic Audit CM (on Cond C) | `TP=1, FP=2, FN=221, TN=1164` (`Spec=99.83%`) | `metrics/confusion_matrices.json` |
| Verified Patch Re-Query Rescue | `X51006619704`: `10/2000 → 2016-01-11` (`0` regressions) | `metrics/refinement_analysis.csv`, `predictions/raw_predictions.json` |
| Qualitative Cases (Table VIII) | `X51005433518`, `X51006619704`, `X51007579725`, `X51005230659`, `X51005442388` | `metrics/per_invoice_metrics.csv`, `metrics/failure_cases_detailed.csv` |
| Isolated `Qwen3-VL-4B-Instruct` Check | 5 receipts, `7.41s` mean latency, `100%` JSON valid, 4/5 clean | `predictions/qwen3_secondary_check.json` |

---

## 3. Scientific Honesty & Remaining Optional Kaggle Experiments
- **No Unfounded 0% Arithmetic Error Claim:** The paper explicitly distinguishes syntactic/range verification pass rate (`99.42%` ACPR) from extraction accuracy (`94.52%` strict total EM; `95.39%` numeric EM `≤ 0.01`) and documents that full line-item conservation laws are logged as `not_applicable_4field_sroie` on 4-field SROIE ground truth.
- **Methodology-to-Benchmark Transparency:** Where `methodology_wang_style.png` defines general invoice capabilities (adaptive grayscale binarization, four conceptual anchor zones, relational line-item parsing, and full arithmetic conservation), Section III faithfully describes each component AND explicitly documents how it is instantiated on SROIE v2 without fabricating unexecuted line-item results.
- **Author Placeholders:** Department, institution, city/country, email addresses, and ORCID IDs use explicit `[Placeholder]` markers to be completed by the authors prior to submission.
- **Optional Future Kaggle Experiments (Not Executed Here):**
  1. Single-view LoRA control (`Abl B0 + LoRA`) to decouple LoRA's standalone gain from multi-view synergy.
  2. Multi-seed replication (e.g., seeds 42, 123, 2024) for variance estimation across runs.
  3. End-to-end itemized evaluation on CORD-v2 or DocILE to exercise Relational Line-Item Parsing and all three conservation equations directly on itemized ground truth.
