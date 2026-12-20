# Reference Verification Report

**Manuscript:** *Multimodal Invoice Information Extraction via Visual Pre-Processing, Spatial Anchoring, Parameter-Efficient Vision-Language Modeling, and Symbolic Verification*  
**Authors:** Emon Hossain, Md. Nasim Hossain, and Lamia Akter  
**Verification Standard:** Every reference `[1]`–`[14]` has been verified for bibliographic accuracy and equipped with a verified clickable DOI (`https://doi.org/...`) or official repository/proceedings URL across `references.bib`, `main.tex`, `paper_ieee_two_column.pdf`, and `paper_editable.docx`.

---

## 1. Complete 14-Reference Verification Matrix

| Ref | Authors & Year | Venue / Source | Clickable Verified Link | Verification Basis |
| :---: | :--- | :--- | :--- | :--- |
| **[1]** | F. Krieger, P. Drews, B. Funk (2023) | *Intell. Syst. Appl.*, vol. 20, p. 200285 | https://doi.org/10.1016/j.iswa.2023.200285 | Full PDF verified in `/research` (`1-s2.0-S2667305323001102-main.pdf`) |
| **[2]** | S. Yashwant, A. Dubey, P. Paikray, G. Thulsiram (2025) | *arXiv:2510.15727* | https://arxiv.org/abs/2510.15727 | Full PDF verified in `/research` (`2510.15727v2.pdf`) |
| **[3]** | T. Saout, F. Lardeux, F. Saubion (2024) | *IEEE Access*, vol. 12, pp. 19872–19886 | https://doi.org/10.1109/ACCESS.2024.3360528 | Full PDF verified in `/research` (`An_Overview_of_Data_Extraction_From_Invoices.pdf`) |
| **[4]** | H. Arslan (2022) | *IEEE Access*, vol. 10, pp. 78398–78413 | https://doi.org/10.1109/ACCESS.2022.3192828 | Full PDF verified in `/research` (`End_to_End_Invoice_Processing_Application_Based_on_Key_Fields_Extraction.pdf`) |
| **[5]** | C. Wang, J. Zhang, Y. Yu (2026) | *Discover Artif. Intell.*, vol. 6, p. 636 | https://doi.org/10.1007/s44163-026-01140-3 | Full PDF verified in `/research` (`s44163-026-01140-3.pdf`) |
| **[6]** | Z. Huang *et al.* (2019) | *Proc. ICDAR*, pp. 1516–1520 | https://doi.org/10.1109/ICDAR.2019.00244 | Independently verified IEEE Xplore DOI; SROIE benchmark |
| **[7]** | Y. Xu *et al.* (2020) | *Proc. ACM SIGKDD*, pp. 1192–1200 | https://doi.org/10.1145/3394486.3403172 | Independently verified ACM DL DOI; cited in [1] Table 1 |
| **[8]** | Y. Xu *et al.* (2021) | *Proc. ACL-IJCNLP*, pp. 2579–2591 | https://doi.org/10.18653/v1/2021.acl-long.201 | Independently verified ACL Anthology DOI; cited in [1] Table 1 |
| **[9]** | W. Yu *et al.* (2021) | *Proc. ICPR*, pp. 4363–4370 | https://doi.org/10.1109/ICPR48806.2021.9412927 | Independently verified IEEE Xplore DOI; cited in [1] Table 1 |
| **[10]** | P. Zhang *et al.* (2020) | *Proc. ACM MM*, pp. 1413–1422 | https://doi.org/10.1145/3394171.3413900 | Independently verified ACM DL DOI; cited in [1] Table 1 |
| **[11]** | Ł. Garncarek *et al.* (2021) | *Proc. ICDAR*, pp. 532–547 | https://doi.org/10.1007/978-3-030-86549-8_34 | Independently verified Springer DOI; cited in [1] Table 1 |
| **[12]** | E. J. Hu *et al.* (2022) | *Proc. ICLR* | https://openreview.net/forum?id=nZeVKeeFYf9 | Independently verified official ICLR 2022 OpenReview URL |
| **[13]** | S. Bai *et al.* (2025) | *arXiv:2502.13923* | https://arxiv.org/abs/2502.13923 | Independently verified official arXiv technical report URL |
| **[14]** | G. Kim *et al.* (2022) | *Proc. ECCV*, pp. 498–517 | https://doi.org/10.1007/978-3-031-19815-1_29 | Independently verified Springer ECCV DOI |

---

## 2. Citation Integrity & Clickability Checks
- **1-to-1 Citation Coverage:** Every entry `[1]`–`[14]` is cited in the manuscript body and present in `references.bib`, `main.tex`, `paper_ieee_two_column.pdf`, and `paper_editable.docx` (zero uncited references, zero missing keys).
- **Clickable Hyperlink Verification:**
  - `paper_ieee_two_column.pdf`: All 14 references embed active clickable URI link annotations (`<a href="https://...">`).
  - `paper_editable.docx`: All 14 references embed native Word OOXML `<w:hyperlink>` external relationships.
  - `main.tex` & `references.bib`: Every entry includes `\href{...}{...}` and `doi`/`url` fields with `hyperref` enabled.
- **Verbatim Fact Verification Against `/research` PDFs:**
  - `[1]` Krieger et al. (2023): 1,059 German enterprise invoices, 259 suppliers, 14 classes, 9-fold vendor-disjoint CV, LayoutLM v1 In 87.61% / Out 70.19% (Gap 17.42%); Table 1 SROIE benchmarks (LayoutLM 95.24%, PICK 96.10%, TRIE 96.18%, LayoutLMv2 97.81%, LAMBERT 98.17%).
  - `[2]` Yashwant et al. (2025): 102 multilingual invoices, Docling v2.48.0 (63% acc, 80% consistency, 20% math errors, 10 s/page) vs. LlamaExtractor (94% acc, 93% consistency, 5% math errors, 30 s/page).
  - `[3]` Saout et al. (2024): Survey paper covering UML invoice schema and ETL challenges with zero empirical benchmarks.
  - `[4]` Arslan (2022): 5,306 Turkish e-archive invoices (957 train / 240 test scanned), YOLOv5 98.07 mAP (0.27 s CPU), TTUR 94.74% F-Score, 90.98% acc, 5.44% CER.
  - `[5]` Wang et al. (2026): 6,349 Chinese power-grid invoices (4,618 electronic, 1,731 paper, 7:2:1 split), paper 0.82 (SAST 0.85), electronic 0.96 (DB/SAST 0.98), preprocessing lift +0.20 on paper.
