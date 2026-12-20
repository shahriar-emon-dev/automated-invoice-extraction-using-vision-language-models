# Empirical Research Results Summary (Auto-Generated From Live Run)

- **Title:** Automated Invoice Information Extraction Using Vision-Language Models
- **Pipeline Version:** v3.0-journal-rigorous
- **Primary Backbone:** `Qwen2.5-VL-3B-Instruct`
- **Execution Mode:** `TRAIN_FULL`
- **PEFT LoRA Active in Cond C/D:** `True` (`/kaggle/working/checkpoints/best_model`)
- **Evaluated Test Receipts:** `347` (`253` In-Sample + `94` Out-of-Sample)
- **Generated:** 2026-11-28 19:43:58

---

## 1. Dataset Stratification (Krieger et al., 2023 Vendor-Disjoint Protocol)
- **Training Split (PEFT SFT):** 532 receipts
- **Validation Split (Early Stopping):** 94 receipts
- **In-Sample Test Pool (Seen Vendors):** 253 receipts (evaluated: 253)
- **Out-of-Sample Test Pool (Unseen Long-Tail Vendors):** 94 receipts (evaluated: 94)

## 2. Measured Quantitative Outcomes (Combined Test Set, n=347)
| Condition | Combined NES F1 | In-Sample F1 | Out-of-Sample F1 | Layout Gap (ΔF1) | Combined Macro EM | ACPR |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Cond A (Raw Base) | 0.9250 | 0.9437 | 0.8747 | +0.0690 | 0.7889 | 0.9856 |
| Cond B (+Spatial Multi-View, Base) | 0.9179 | 0.9397 | 0.8590 | +0.0807 | 0.7464 | 0.9827 |
| Cond C (+Multi-Epoch LoRA) | 0.9640 | 0.9792 | 0.9229 | +0.0564 | 0.8401 | 0.9914 |
| Cond D (Full Pipeline) | 0.9647 | 0.9802 | 0.9229 | +0.0574 | 0.8408 | 0.9942 |

## 3. Stage 3 Unsupervised Audit & Stage 4 Refinement Telemetry (Measured)
- **Violating Receipts Flagged:** 3 / 347
- **Total Flagged Field Violations:** 3
- **Audit-Passed Refinements:** 1 (33.3%)
- **Verified Ground-Truth Rescues / Regressions:** 1 rescues / 0 regressions
- **Stage 3 Diagnostic Audit Performance:** Precision=0.333, Recall=0.005, Specificity=0.998, F1=0.009

## 4. Objective Hypothesis Evaluation
- **$H_1$ (Global-Local Spatial Grounding, B vs. A):** `NOT SUPPORTED` (ΔCombined F1 = -0.0071)
- **$H_2$ (Multi-Epoch LoRA Adaptation, C vs. B):** `SUPPORTED` (ΔCombined F1 = +0.0461)
- **$H_3$ (Deterministic Audit & Refinement, D vs. C):** `SUPPORTED` (ΔACPR = +0.0029, ΔF1 = +0.0007)
- **$H_4$ (Long-Tail Layout Robustness, ΔF1 D vs. A):** `SUPPORTED` (ΔF1 A=+0.0690 -> D=+0.0574)
