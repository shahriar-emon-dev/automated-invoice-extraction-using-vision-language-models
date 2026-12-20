# Kaggle Execution Guide & Operational Runbook

**Project Title:** Automated Invoice Information Extraction Using Vision-Language Models  
**Notebook File:** `automated-invoice-extraction-research-complete.ipynb`  
**Target Environment:** Kaggle Notebooks (NVIDIA Tesla T4 x2 or NVIDIA Tesla P100 16GB)  

---

## 1. Kaggle Environment & Hardware Configuration

Before launching notebook execution on Kaggle, configure the session settings in the right-hand **Notebook Options** panel:

| Setting | Required Value | Notes / Rationale |
| :--- | :--- | :--- |
| **Accelerator** | **GPU T4 x2** (or **GPU P100**) | Required for multi-modal VLM inference and LoRA backward passes. Do NOT use CPU. |
| **Language** | **Python** | Python 3.10 / 3.13 default Kaggle image. |
| **Persistence** | **Variables and Files** (Recommended) | Preserves checkpoint files across browser disconnects. |
| **Environment** | **Always use latest environment** | Ensures PyTorch $\ge 2.1$ and Transformers $\ge 4.49$ are available. |
| **Internet** | **On** (or Off if datasets attached) | If models and SROIE are attached locally, internet is NOT required. |

---

## 2. Attaching Required Kaggle Models & Datasets

Ensure the following 3 resources are attached to your Kaggle notebook under `/kaggle/input`:

### 1. SROIE 2019 Dataset (Primary Benchmark)
- **Kaggle Dataset:** `urbikn/sroie-datasetv2`
- **Expected Input Path:** `/kaggle/input/datasets/urbikn/sroie-datasetv2/SROIE2019`
- **Verification:** Contains `train/img`, `train/box`, `train/entities`, `test/img`, `test/box`, `test/entities`.

### 2. Primary Extraction & Fine-Tuning Model (Qwen2.5-VL-3B-Instruct)
- **Kaggle Model Hub:** `qwen-lm/qwen2.5-vl` (Variation: `3b-instruct`, Version: `2`)
- **Expected Input Path:** `/kaggle/input/models/qwen-lm/qwen2.5-vl/transformers/3b-instruct/2`
- **Used For:** Condition A, Condition B, LoRA Fine-Tuning, Condition C, and Condition D.

### 3. Secondary Evaluation Model (Qwen3-VL-4B-Instruct)
- **Kaggle Model Hub:** `qwen-lm/qwen-3-vl` (Variation: `4b-instruct`, Version: `1`)
- **Expected Input Path:** `/kaggle/input/models/qwen-lm/qwen-3-vl/transformers/4b-instruct/1`
- **Used For:** Section 22.1 qualitative model-assisted comparative benchmark (kept strictly isolated from ground truth metrics).

---

## 3. Selecting the Execution Mode

The notebook is controlled by `CONFIG.execution_mode` in **Cell 04**. Adjust this single string to match your execution goal:

```python
# In Cell 04:
CONFIG.execution_mode = "pilot"  # Options: "pilot", "train_pilot", "train_full", "eval_full", "audit"
```

### Execution Mode Summary:

| Mode | Purpose | Dataset Scope | Estimated Runtime | Checkpoint Generated |
| :--- | :--- | :--- | :--- | :--- |
| **`"audit"`** | Environment & dataset preflight check | Scans directory, audits labels | ~30 seconds | None |
| **`"pilot"`** *(Recommended 1st Run)* | Complete end-to-end smoke test | 5 In-Sample, 5 Out-Sample test receipts | ~3 to 5 minutes | Uses base model |
| **`"train_pilot"`** | LoRA backward pass & checkpoint verification | 20 training receipts, 1 epoch | ~5 to 8 minutes | Generates `best_model` |
| **`"train_full"`** | Full thesis fine-tuning & evaluation | 532 train, 94 val, 347 test receipts | ~45 to 75 minutes | Generates `best_model` |
| **`"eval_full"`** | Full benchmark evaluation on test receipts | 250 In-Sample, 97 Out-of-Sample | ~25 to 35 minutes | Evaluates all 4 conditions |

> [!TIP]
> **Recommended Workflow:**
> 1. Run the notebook first with `CONFIG.execution_mode = "pilot"` to verify that processor loading, spatial macro-ROIs, arithmetic audit, visualizations, and all 15 artifact exports execute flawlessly.
> 2. Change `CONFIG.execution_mode = "train_full"` and select **Run All** to conduct the full research training and evaluation.

---

## 4. How the Processor Incompatibility is Handled

On Kaggle environments with Transformers $\ge 4.49$ / $5.x$, loading `/kaggle/input/models/qwen-lm/qwen2.5-vl/transformers/3b-instruct/2` directly via `AutoProcessor.from_pretrained` fails with:
`ValueError: Unrecognized image processor in /kaggle/input/models/qwen-lm/qwen2.5-vl/transformers/3b-instruct/2`.

The notebook solves this automatically through `ProcessorManager` in **Cell 20**:
1. Copies only lightweight metadata/JSON files (~5 MB) from the read-only model directory to `/kaggle/working/processor_config`.
2. Updates `preprocessor_config.json` by setting `"image_processor_type": "Qwen2VLImageProcessor"`.
3. Loads `AutoProcessor.from_pretrained("/kaggle/working/processor_config")` instantly.
4. Loads `Qwen2_5_VLForConditionalGeneration` directly from the original read-only Kaggle path `/kaggle/input/models/qwen-lm/qwen2.5-vl/transformers/3b-instruct/2` without copying any multi-gigabyte safetensors weights to disk.

This ensures zero disk quota wastage, avoids kernel OOM crashes, and executes in under 2 seconds.

---

## 5. Fault-Tolerance & Session Resumption

The experiment orchestrator (**Cell 48**) includes **incremental prediction caching**:
- Each processed receipt is immediately cached to `/kaggle/working/predictions/raw_predictions.json`.
- If the Kaggle kernel restarts or your browser disconnects, rerunning the cell will automatically detect previously completed partitions and resume from the exact receipt where it stopped, guaranteeing zero lost progress.

---

## 6. Downloading Research Artifacts from Kaggle

Upon completion, **Cell 58** creates a self-contained archive at `/kaggle/working/invoice_extraction_results.zip`.

### Download Steps:
1. In the Kaggle notebook interface, navigate to the right-hand sidebar.
2. Click the **Data** tab.
3. Expand the **Output** directory (`/kaggle/working/`).
4. Locate `invoice_extraction_results.zip`.
5. Click the three vertical dots (`...`) next to the zip file and select **Download**.

### Contents of the Downloaded Archive:
- **11 CSV Artifacts:**
  - `overall_metrics.csv`
  - `field_level_metrics.csv`
  - `per_invoice_metrics.csv`
  - `condition_comparison.csv`
  - `ablation_results.csv`
  - `statistical_tests.csv`
  - `confidence_intervals.csv`
  - `computational_efficiency.csv`
  - `literature_comparison.csv`
  - `error_analysis.csv`
  - `refinement_analysis.csv`
- **3 JSON Artifacts:**
  - `research_results.json`
  - `experiment_configuration.json`
  - `training_history.json`
- **1 Markdown Synthesis:**
  - `evaluation_summary.md`
- **12 High-Resolution Visualizations (300 DPI):**
  - `fig1_dataset_audit_distribution.png`
  - `fig2_vendor_stratification.png`
  - `fig3_preprocessing_comparison.png`
  - `fig4_spatial_macro_anchors.png`
  - `fig5_training_validation_curves.png`
  - `fig6_bootstrap_confidence_intervals.png`
  - `fig7_benchmark_and_layout_gap.png`
  - `fig8_field_level_heatmap.png`
  - `fig9_per_field_metrics.png`
  - `fig10_latency_vs_performance.png`
  - `fig11_error_taxonomy_distribution.png`
  - `fig12_sample_prediction_vs_gt.png`
