# Automated Invoice Information Extraction Using Vision Language Models

**Authors:** Emon Hossain, Md. Nasim Hossain, Lamia Akter  
**Institution:** Department of Computer Science and Engineering, Shanto-Mariam University of Creative Technology (SMUCT), Dhaka, Bangladesh  
**Supervisor:** Faisal Imran, Head of the Department, Dept. of CSE, SMUCT

---

## Overview

This repository contains the complete implementation, Kaggle experimental outputs, statistical audits, figures, IEEE conference manuscript, SMUCT undergraduate thesis book, and final defense materials for our OCR-free automated invoice extraction framework built on **Qwen2.5-VL-3B-Instruct** with **PEFT LoRA** fine-tuning on a single offline NVIDIA Tesla T4 GPU.

![Three-Phase Methodology Architecture](methodology_wang_style.png)

### Three-Phase OCR-Free Pipeline
1. **Phase 1 — Guarded Image Pre-Processing:** Foreground margin cropping (`≥15%` ink area guard, `2.5%` safety padding), consensus Hough deskewing (`≥3` lines, `std < 5°`, `0.5°–12°`), and mild CIELAB `L*`-channel CLAHE (`clipLimit=1.5`, `8×8`) while preserving RGB strokes.
2. **Phase 2 — Spatial Macro-ROI Anchoring & PEFT LoRA:**
   - **Method 1 (Spatial Anchoring):** Three synchronized views (`V1`: Full receipt `768 px`, `V2`: Header/Address `0–45%` at `448 px`, `V3`: Summary Totals `45–100%` at `448 px`) passed in one forward pass.
   - **Method 2 (PEFT LoRA SFT):** Frozen Vision Encoder + LoRA (`r=16, α=32, dropout=0.10`) across 7 language decoder projections (`37,152,768 / 3,791,775,744 = 0.98%` trainable parameters), assistant-only `-100` loss masking, FP16 frozen base + FP32 LoRA/AdamW + `GradScaler`, early stopped at Epoch 4 (**Best = Epoch 2**, Val Loss `0.0365`, `268` optimizer steps, `199.9 min` on Tesla T4).
3. **Phase 3 — Deterministic Symbolic Audit & Safety-Gated Refinement:** Label-free calendar, currency, structural, and unit-tested conservation validation (`Subtotal + Tax - Discount = Total`, `ε = 0.05`), bounded `max_retries = 1` high-contrast visual patch re-query with a zero-regression safety gate, and ISO 8601 (`YYYY-MM-DD`) standardization.

---

## Verified Headline Results (ICDAR 2019 SROIE v2, `n = 347` Locked Test Receipts)

Evaluated under a leakage-free Krieger-protocol vendor-stratified split (`532` Train / `94` Validation / `253` Seen In-Sample Test / `94` Unseen Long-Tail Out-of-Sample Test; `1,735` total inference passes):

| Ablation Tier | In-Sample F1 | Out-of-Sample F1 | Combined F1 | Bias Gap (ΔF1) | Doc Exact Match | CER | Total RMSE | JSON Valid | Latency (T4) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Cond A** (Raw Base Zero-Shot) | 94.37% | 87.47% | 92.50% | 6.90% | 41.21% | 6.39% | 4.509 | 100% | 7.08 s |
| **Abl B0** (+Phase 1 Prep Only) | 95.55% | 88.56% | 93.66% | 6.99% | 43.23% | 5.10% | 3.605 | 100% | 7.22 s |
| **Cond B** (+3-View Base Zero-Shot) | 93.97% | 85.90% | 91.79% | 8.07% | 35.45% | 6.26% | 49.412 | 100% | 7.56 s |
| **Cond C** (+Epoch 2 LoRA FT) | 97.92% | 92.29% | 96.40% | 5.64% | 51.30% | 2.86% | 0.730 | 100% | 11.10 s |
| **Cond D (Full Pipeline)** | **98.02%** | **92.29%** | **96.47%** | **5.74%** | **51.59%** | **2.80%** | **0.730** *(0.121 Out)* | **100%** | **11.12 s** |

- **Statistical Verification:** 1,000-resample Bootstrap 95% CI `[95.46%, 97.41%]`; Paired McNemar `p = 0.00019` (Cond A vs D, 62 recoveries vs 26 regressions; `p < 0.0001` for Cond B vs C); Paired Wilcoxon `p < 0.0001`.
- **Phase 3 Audit Safety:** `99.83%` audit specificity, `0` regressions across all `1,388` test fields, `ACPR = 99.42%` (`100%` unseen), `+0.018 s` overhead.
- **Isolated Sanity Reference:** `Qwen3-VL-4B-Instruct` evaluated separately on 5 sample receipts (`4/5` exact, `7.41 s/doc`).

---

## Key Repository Contents

- `automated-invoice-extraction-research-lora-guarded (4).ipynb` — Complete 59-cell Kaggle experiment notebook (preprocessing, spatial anchoring, PEFT LoRA training, 5-tier ablation, statistical tests, and artifact generation).
- `output/metrics/` — All verified experimental CSV and JSON outputs (`overall_metrics.csv`, `field_level_metrics.csv`, `ablation_results.csv`, `statistical_tests.csv`, `confidence_intervals.csv`, `error_analysis.csv`, `refinement_analysis.csv`, `secondary_model_qualitative.csv`, etc.).
- `output/logs/training_history.json` — Epoch-by-epoch and 268-step LoRA training and validation logs.
- `output/final_paper/conference_paper_final/SMUCT_Conference_Paper_Final_Fixed.pdf` — Final 6-page IEEE two-column conference manuscript (`.pdf` & `.docx`).
- `output/final_paper/thesis_book/SMUCT_Thesis_Book_Natural_Final_Synced.docx` — Complete SMUCT B.Sc. thesis book.
- `output/SMUCT_Thesis_Defense_Final.pptx` — Final defense presentation slides (12 core + 2 backup slides).
- `SMUCT_Thesis_Code_Analysis_Viva_QA_Tables_Visuals.pdf` — Complete code-to-results defense Q&A guide with verbatim snippets, tables, and charts.
