# Research Methodology to Implementation Mapping

**Project Title:** Automated Invoice Information Extraction Using Vision-Language Models  
**Backbone Architecture:** Qwen2.5-VL-3B-Instruct (`/kaggle/input/models/qwen-lm/qwen2.5-vl/transformers/3b-instruct/2`)  
**Secondary Qualitative Benchmark:** Qwen3-VL-4B-Instruct (`/kaggle/input/models/qwen-lm/qwen-3-vl/transformers/4b-instruct/1`)  
**Target Dataset:** ICDAR 2019 SROIE v2 (`/kaggle/input/datasets/urbikn/sroie-datasetv2/SROIE2019`)  
**Pipeline Formulation:** $\Psi = \Psi_{\text{norm}} \circ \Psi_{\text{audit}} \circ \Psi_{\text{refine}} \circ \Psi_{\text{vlm}} \circ \Psi_{\text{anchor}} \circ \Psi_{\text{prep}}$

---

## 1. Executive Overview

This document provides a formal, bidirectional mapping between the theoretical framework defined in the thesis specification (*Invoice Information Extraction VLM Thesis Framework*) and the concrete source code implemented in `automated-invoice-extraction-research-complete.ipynb`.

The research methodology resolves the catastrophic error cascading inherent in traditional two-stage OCR $\to$ LayoutLM pipelines by establishing an end-to-end multimodal sequence of visual preprocessing, spatial macro-region anchoring, parameter-efficient LoRA adaptation, deterministic arithmetic verification, targeted visual patch refinement, and ISO semantic normalization.

```
+--------------------------------------------------------------------------------------------------+
|                                    SEQUENTIAL RESEARCH PIPELINE                                  |
+--------------------------------------------------------------------------------------------------+
| Raw Invoice Image                                                                                |
|        |                                                                                         |
|        v                                                                                         |
| [Stage 0: Image Preprocessing (Psi_prep)] ----------> Deskewing + CLAHE Contrast Enhancement     |
|        |                                                                                         |
|        v                                                                                         |
| [Stage 1: Spatial Macro-Anchoring (Psi_anchor)] ----> Header, Address, Table, Summary Macro-ROIs |
|        |                                                                                         |
|        v                                                                                         |
| [Stage 2: Multimodal VLM Extraction (Psi_vlm)] -----> Qwen2.5-VL-3B + PEFT LoRA (r=16, a=32)    |
|        |                                                                                         |
|        v                                                                                         |
| [Stage 3: Arithmetic & Consistency Audit (Psi_audit)] Multi-Rule Financial Conservation Check   |
|        |                                                                                         |
|        +-----> [Violation Detected?] --YES--> [Stage 4: Visual Patch Refinement (Psi_refine)]    |
|        |                                      (Targeted Crop Re-query with Clarification Prompt) |
|        |                                                        |                                |
|        +-------------------------<------------------------------+                                |
|        |                                                                                         |
|        v                                                                                         |
| [Stage 5: Semantic Normalization (Psi_norm)] -------> ISO 8601 Dates, Decimal Totals, Canonical  |
|        |                                                                                         |
|        v                                                                                         |
| Final Normalized JSON Output                                                                     |
+--------------------------------------------------------------------------------------------------+
```

---

## 2. Research Questions & Experimental Conditions

The methodology directly answers the Main Research Question (MRQ) and four Secondary Research Questions (SRQs) through four experimental conditions:

| Research Question | Focus Area | Addressed By | Corresponding Condition | Primary Notebook Implementation |
| :--- | :--- | :--- | :--- | :--- |
| **MRQ** | Can a unified sequential framework outperform cascading OCR pipelines? | Full Pipeline vs Baselines | **Condition D vs A, B, C** | Section 21 (`run_single_document_pipeline`), Section 22 (`run_experiment_pipeline`) |
| **SRQ 1** | Impact of layout-preserving preprocessing & spatial macro-anchoring | Spatial Grounding | **Condition B vs Condition A** | Section 8 (`preprocess_document_image`), Section 9 (`extract_spatial_macro_rois`) |
| **SRQ 2** | Effectiveness of PEFT LoRA on multimodal document extraction | Domain Adaptation | **Condition C vs Condition B** | Section 14 (`run_lora_fine_tuning`), Section 10 (`QwenVLMAdapter`) |
| **SRQ 3** | Elimination of hallucinations via deterministic arithmetic auditing | Post-Hoc Verification | **Condition D vs Condition C** | Section 16 (`DeterministicInvoiceValidator`), Section 17 (`targeted_visual_refine`) |
| **SRQ 4** | Generalization across unseen long-tail vendor templates | Vendor Layout Bias | **In-Sample vs Out-of-Sample Split** | Section 7 (`stratify_sroie_by_vendor`), Section 23 (`df_table`, `fig7`) |

---

## 3. Detailed Stage-by-Stage Implementation Mapping

### 3.1 Stage 0: Layout-Preserving Image Preprocessing ($\Psi_{\text{prep}}$)
- **Theoretical Definition:** $\mathbf{I}_{\text{prep}} = \Psi_{\text{prep}}(\mathbf{I}_{\text{raw}}) = f_{\text{CLAHE}}(f_{\text{deskew}}(\mathbf{I}_{\text{raw}}))$
- **Formula:**
  - Deskew: $\theta = \operatorname{median}(\{\theta_i \mid \text{HoughLinesP}(\mathbf{E})\})$, rotation by $-\theta$ with border replication.
  - CLAHE: Contrast Limited Adaptive Histogram Equalization with clip limit $C_L = 2.0$, tile grid $8 \times 8$.
- **Notebook Implementation:**
  - **Section:** Section 8 (Cells 15–16)
  - **Functions:** `preprocess_document_image(image_input, apply_clahe=True, apply_deskew=True)`, `deskew_document_image(image)`
  - **Artifact Generated:** Publication Figure 3 (`fig3_preprocessing_comparison.png`)
  - **Kaggle Execution Safety:** Uses pure OpenCV and PIL; does not alter native aspect ratio or destroy small receipt text.

### 3.2 Stage 1: Spatial Macro-Region Anchoring ($\Psi_{\text{anchor}}$)
- **Theoretical Definition:** Partitioning receipt canvas into functional semantic zones:
  $$\Psi_{\text{anchor}}(\mathbf{I}_{\text{prep}}) = \{\mathbf{R}_{\text{header}}, \mathbf{R}_{\text{address}}, \mathbf{R}_{\text{table}}, \mathbf{R}_{\text{summary}}\}$$
- **Coordinate Formulations:**
  - Header Zone: $[0, 0, W, 0.35 \times H]$ (Vendor name, receipt title, transaction date, tax invoice indicators).
  - Address Zone: $[0, 0.10 \times H, W, 0.45 \times H]$ (Store address, postal codes, contact numbers).
  - Table Zone: $[0, 0.25 \times H, W, 0.80 \times H]$ (Line item descriptions, unit prices, quantities).
  - Summary Zone: $[0, 0.60 \times H, W, H]$ (Subtotals, taxes, cash, change, grand total payable).
- **Notebook Implementation:**
  - **Section:** Section 9 (Cells 17–18)
  - **Functions:** `extract_spatial_macro_rois(image)`
  - **Artifact Generated:** Publication Figure 4 (`fig4_spatial_macro_anchors.png`)
  - **Validation:** Bounding box coordinates validated to prevent out-of-bounds slicing and zero-pixel crops.

### 3.3 Stage 2: Multimodal VLM Extraction & LoRA Adaptation ($\Psi_{\text{vlm}}$)
- **Theoretical Definition:** Auto-regressive generation conditioned on multimodal prompt:
  $$\mathbf{Y}_{\text{pred}} = \operatorname{argmax}_{\mathbf{Y}} \prod_{t=1}^T P(y_t \mid y_{<t}, \mathbf{I}_{\text{prep}}, \mathbf{R}, \mathbf{X}_{\text{prompt}}; \mathbf{\Theta}_{\text{base}} \oplus \Delta \mathbf{\Theta}_{\text{LoRA}})$$
- **Architecture Specifications:**
  - Model: `Qwen2.5-VL-3B-Instruct`
  - Quantization / Precision: `torch.bfloat16` (or `torch.float16`)
  - LoRA Configuration:
    - Rank $r = 16$, Alpha $\alpha = 32$, Dropout = $0.05$
    - Target Modules: Attention projections (`q_proj`, `k_proj`, `v_proj`, `o_proj`) and MLP projections (`gate_proj`, `up_proj`, `down_proj`)
    - Vision Tower: Frozen to ensure parameter efficiency and prevent catastrophic forgetting of spatial representations.
  - SFT Multimodal Loss Masking:
    - `labels = -100` on system prompts, user queries, visual grid tokens (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`), and padding tokens.
    - Loss computed strictly on assistant response tokens (JSON structure).
- **Notebook Implementation:**
  - **Section:** Section 10 (Cells 19–20), Section 14 (Cells 29–30)
  - **Classes/Functions:** `ProcessorManager`, `QwenVLMAdapter`, `SROIEFineTuningDataset`, `run_lora_fine_tuning`
  - **Artifacts Generated:**
    - Checkpoint: `/kaggle/working/checkpoints/best_model`
    - History: `/kaggle/working/logs/training_history.json`
    - Publication Figure 5: Training & Validation Loss Curves (`fig5_training_validation_curves.png`)
  - **Processor Incompatibility Fix:** Clones lightweight config directory into `/kaggle/working/processor_config`, maps `image_processor_type` to `"Qwen2VLImageProcessor"`, loads processor safely without copying 6 GB model weights.

### 3.4 Stage 3: Deterministic Multi-Rule Verification & Audit ($\Psi_{\text{audit}}$)
- **Theoretical Definition:** Deterministic constraint satisfaction program enforcing non-statistical financial conservation laws:
  $$\Psi_{\text{audit}}(\mathbf{Y}_{\text{cand}}) \to \{\text{Valid}, \text{Flagged Fields}\}$$
- **Mathematical Invariants Enforced:**
  1. Quantity-Price Invariant: $|(Q_i \times P_i) - T_i| \le \epsilon$
  2. Subtotal Invariant: $|\sum_{i=1}^n T_i - \text{Subtotal}| \le \epsilon$
  3. Grand Total Invariant: $|\text{Subtotal} + \text{Tax} - \text{Discount} - \text{Total}| \le \epsilon$
  4. Positive Monetary Range: $0.01 \le \text{Total} \le 100,000.00$
  5. Calendar Invariant: Valid Gregorian date ($1 \le \text{day} \le 31$, $1 \le \text{month} \le 12$, $1990 \le \text{year} \le 2030$).
- **Notebook Implementation:**
  - **Section:** Section 16 (Cells 33–34)
  - **Class:** `DeterministicInvoiceValidator`
  - **Methods:** `normalize_date`, `normalize_amount`, `validate_and_refine`
  - **Metric Reported:** Arithmetic Consistency Pass Rate (ACPR).

### 3.5 Stage 4: Targeted Visual Patch Refinement Loop ($\Psi_{\text{refine}}$)
- **Theoretical Definition:** Dynamic, targeted spatial re-querying triggered exclusively when Stage 3 flags a constraint violation:
  $$\mathbf{Y}_{\text{refined}} = \Psi_{\text{refine}}(\mathbf{I}_{\text{prep}}, \mathbf{Y}_{\text{cand}}, \mathcal{F}_{\text{flagged}})$$
- **Mechanism:**
  - If `total` is flagged: Crops high-contrast patch of the Summary Zone $[0, 0.65 \times H, W, H]$, applies targeted prompt: `"Read the grand total price number from this receipt crop. Output JSON: {\"total\": \"...\"}"`.
  - If `date` is flagged: Crops Header/Date patch $[0, 0, W, 0.35 \times H]$, applies targeted prompt: `"Read only the transaction date from this receipt crop. Output JSON: {\"date\": \"...\"}"`.
  - Greedy decoding (`do_sample=False`, `max_new_tokens=64`).
  - Single-retry bound (`max_retries = 1`) to guarantee deterministic bounded latency.
- **Notebook Implementation:**
  - **Section:** Section 17 (Cells 35–36)
  - **Function:** `targeted_visual_refine`
  - **Artifact Generated:** `refinement_analysis.csv` tracking violation triggers, successful rescues, and recovery rate.

### 3.6 Stage 5: Semantic Normalization & Schema Standardizer ($\Psi_{\text{norm}}$)
- **Theoretical Definition:** Canonical formatting to ensure strict audit compliance and eliminate superficial character mismatches:
  - Date Standard: ISO 8601 string (`YYYY-MM-DD`).
  - Amount Standard: Positive float string formatted to 2 decimal places (`#.##`).
  - Text Standard: Whitespace collapsed, punctuation cleaned, uppercase vendor name.
- **Notebook Implementation:**
  - **Section:** Section 18 (Cells 37–38)
  - **Function:** `semantic_normalize_prediction`
  - **Artifact Generated:** `/kaggle/working/predictions/normalized_predictions.json`

---

## 4. Evaluation Engine & Statistical Methodology

The evaluation engine implements a dual-protocol assessment:
1. **Normalized Exact Match (NEM):** Strict field-value string equality after canonical ISO normalization.
2. **Thresholded Normalized Edit Similarity (NES F1):** Levenshtein distance at $\tau = 0.80$ to measure character-level fidelity while penalizing missing fields.

### 4.1 Statistical Significance & Confidence Intervals
- **Bootstrap 95% Confidence Intervals:** 1,000 resamples with replacement computed per condition on both In-Sample and Out-of-Sample partitions.
- **Paired McNemar's Test:** Chi-squared contingency test with continuity correction on document-level binary success:
  $$\chi^2 = \frac{(|b - c| - 1)^2}{b + c}, \quad \text{df} = 1$$
- **Paired Wilcoxon Signed-Rank Test:** Non-parametric test on continuous per-document mean NES scores.
- **Notebook Implementation:** Section 20 (Cells 41–42), producing Figure 6 (`fig6_bootstrap_confidence_intervals.png`) and `statistical_tests.csv`.

---

## 5. Artifact Directory Structure

Executing the complete notebook produces the following verified directory layout in `/kaggle/working/`:

```
/kaggle/working/
├── checkpoints/
│   └── best_model/
│       ├── adapter_config.json
│       ├── adapter_model.safetensors
│       └── README.md
├── metrics/
│   ├── overall_metrics.csv
│   ├── field_level_metrics.csv
│   ├── per_invoice_metrics.csv
│   ├── condition_comparison.csv
│   ├── ablation_results.csv
│   ├── statistical_tests.csv
│   ├── confidence_intervals.csv
│   ├── computational_efficiency.csv
│   ├── literature_comparison.csv
│   ├── error_analysis.csv
│   └── refinement_analysis.csv
├── visualizations/
│   ├── fig1_dataset_audit_distribution.png
│   ├── fig2_vendor_stratification.png
│   ├── fig3_preprocessing_comparison.png
│   ├── fig4_spatial_macro_anchors.png
│   ├── fig5_training_validation_curves.png
│   ├── fig6_bootstrap_confidence_intervals.png
│   ├── fig7_benchmark_and_layout_gap.png
│   ├── fig8_field_level_heatmap.png
│   ├── fig9_per_field_metrics.png
│   ├── fig10_latency_vs_performance.png
│   ├── fig11_error_taxonomy_distribution.png
│   └── fig12_sample_prediction_vs_gt.png
├── predictions/
│   ├── raw_predictions.json
│   └── normalized_predictions.json
├── logs/
│   ├── training_history.json
│   └── execution_profile.json
├── research_outputs/
│   ├── research_results.json
│   ├── experiment_configuration.json
│   └── evaluation_summary.md
└── invoice_extraction_results.zip
```
