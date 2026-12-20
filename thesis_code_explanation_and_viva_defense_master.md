# AUTOMATED INVOICE INFORMATION EXTRACTION USING VISION LANGUAGE MODELS
## Simple, Jargon-Free Thesis Viva & Final Defense Master Guide (Easy English + সহজ বাংলা)

**Authors:** Emon Hossain (`223071044`), Md. Nasim Hossain (`223071050`), Lamia Akter (`223071040`)  
**Department:** Department of Computer Science and Engineering, Shanto-Mariam University of Creative Technology (SMUCT)  
**Verified Source:** Committed Full Kaggle Run (`TRAIN_FULL`, 347 Locked SROIE v2 Test Receipts) — **100% Synced with Final Thesis Book & Conference Paper**

---

# QUICK 1-PAGE CHEAT SHEET (ডিফেন্সের আগে ৫ মিনিটে রিভিশন)

### ১. ২-মিনিটের ওপেনিং স্পিচ (Opening Pitch)
> *"Honorable Chairman, Supervisor, and External Members, our thesis is titled **Automated Invoice Information Extraction Using Vision Language Models**. In everyday business, bills and thermal receipts arrive in wildly different layouts with faded ink and scanner tilt. Traditional OCR pipelines break whenever faded ink causes an early reading mistake, and coordinate-based transformers drop sharply when unseen new vendors appear. Cloud LLMs are slow and raise financial data-privacy risks.*
>
> *To solve this, we built an **OCR-free, three-phase framework** on an open-weight 3B Vision-Language Model (`Qwen2.5-VL-3B-Instruct`) that runs **100% offline on a single GPU**. Phase 1 cleans raw scans without losing text sharpness; Phase 2 anchors key receipt regions using three synchronized views and adapts only **0.98%** of weights via LoRA; and Phase 3 runs deterministic validity checks, a single-retry visual zoom rescue, and ISO 8601 standardization.*
>
> *Tested on 347 vendor-stratified ICDAR 2019 SROIE receipts separating seen and unseen merchants, our full pipeline lifts Macro-F1 from **92.50% to 96.47%** (98.02% on seen vendors, 92.29% on unseen vendors), compresses the vendor layout bias gap down to **5.74%**, cuts monetary total RMSE by **84%** (from 4.509 to 0.730, and 0.121 on unseen vendors), achieves **100% valid JSON**, and runs offline in **11.12 seconds per receipt**."*

### ২. মনে রাখার মতো আসল সংখ্যাগুলো (Verified `TRAIN_FULL` Numbers)

| Item | Exact Verified Value | সহজ বাংলায় মনে রাখার টিপস |
|---|---|---|
| **Dataset** | ICDAR 2019 SROIE v2 (`973` receipts total) | `532` Train + `94` Val + `347` Test (`253` Seen + `94` Unseen) |
| **4 Target Fields** | `company`, `date`, `address`, `total` | প্রতিটি রিসিট থেকে এই ৪টা ডেটা বের করে |
| **Primary Model** | `Qwen2.5-VL-3B-Instruct` (`3.79B` total) | Vision Encoder ফ্রিজ, শুধু **`0.98%`** (`37.15M`) LoRA ট্রেইন |
| **Best Checkpoint** | **Epoch 2** (`val_loss = 0.0365`, `val_F1 = 98.96%`) | Epoch 4-এ Early Stop (মোট ২০০ মিনিট, ১টি T4 GPU) |
| **Cond A (Raw Base)** | `92.50%` F1 (`94.37%` In / `87.47%` Out), RMSE `4.509` | একদম খালি বেস মডেল, কোনো প্রসেসিং বা ট্রেনিং ছাড়া |
| **Abl B0 (+Phase 1)** | `93.66%` F1 (`+1.16%`), RMSE `3.605`, `7.23s` | শুধু ছবি পরিষ্কার করেই ফ্রি উন্নতি! |
| **Cond B (+Zero-Shot Crop)** | `91.79%` F1, RMSE **`49.41`** (Out `93.38`) | **H1 Rejected!** ট্রেনিং ছাড়া জুম করলে মডেল কনফিউজ হয় |
| **Cond C (+Epoch 2 LoRA)** | `96.40%` F1 (`97.92%` In / `92.29%` Out), RMSE `0.730` | **H2 Supported (`p < 0.0001`)** — বিশাল জাম্প! |
| **Cond D (Full Pipeline)** | **`96.47%` F1** (`98.02%` In / `92.29%` Out), Doc Exact **`51.59%`** | **H4 Supported (`p = 0.00019`)**, `100%` Valid JSON, `11.12s` |
| **Vendor Bias Gap (ΔF1)** | **`5.74%`** (Raw ছিল `6.90%`, Cond B ছিল `8.07%`) | আগের পেপারে ছিল `17.42%` থেকে `43%` (~৩ গুণ কম!) |
| **Phase 3 Audit (H3)** | `99.83%` specificity, **`0` regressions**, `1` rescue (`X51006619704`) | তারিখ `10/2000 → 2016-01-11` উদ্ধার করেছে; `0.02s` ওভারহেড |
| **Secondary Sanity Check** | `Qwen3-VL-4B-Instruct` (Zero-shot, 5 receipts) | `4/5` exact (`7.41s`), শুধু প্রাইমারি রেজাল্ট থেকে আলাদা রাখা |

---

# PART 1: BASIC THESIS OVERVIEW, PROBLEM & MOTIVATION (Q1–Q10)

### Q1. What is your thesis about in simple words?
- **English:** Our thesis builds an automated, offline AI system that reads scanned paper receipts and extracts four key accounting fields—Company Name, Date, Store Address, and Grand Total—into clean, database-ready JSON without using traditional OCR software.
- **বাংলা:** আমাদের থিসিসে আমরা এমন একটা অফলাইন AI সিস্টেম বানিয়েছি, যা স্ক্যান করা রিসিটের ছবি সরাসরি দেখে (আলাদা OCR সফটওয়্যার ছাড়াই) ৪টি জরুরি তথ্য—দোকানের নাম, তারিখ, ঠিকানা এবং মোট টাকা—একদম নির্ভুল JSON আকারে বের করে।

### Q2. Why is manual invoice entry a problem in real businesses?
- **English:** Entering bills by hand takes several minutes per document, increases back-office labor costs, and introduces roughly 1%–4% human typing errors. In accounting, a single wrong digit in a total breaks payment reconciliation and stalls ERP workflows.
- **বাংলা:** হাতে টাইপ করে ইনভয়েস এন্ট্রি দিতে প্রতি বিলে কয়েক মিনিট লাগে, খরচ বাড়ে, আর ১%–৪% মানুষের ভুল হয়। অ্যাকাউন্টিংয়ে টাকার অঙ্কে মাত্র একটা ডিজিট ভুল হলেই পুরো হিসাব আটকে যায়।

### Q3. Why is automated invoice extraction harder than normal text scanning?
- **English:** Invoices have no universal template—every shop puts its logo, date, address, and grand total in a different place. On top of that, thermal receipts fade unevenly, flatbed scans leave huge blank borders, and numeric errors carry far higher financial risk than ordinary typos.
- **বাংলা:** সব দোকানের রিসিটের ডিজাইন আলাদা। তার ওপর থার্মাল কাগজের কালি ফ্যাকাশে হয়ে যায়, স্ক্যান করলে চারপাশে অনেক খালি সাদা জায়গা থাকে, আর সাধারণ লেখার বানান ভুলের চেয়ে টাকার অঙ্ক ভুল হওয়ার ঝুঁকি অনেক বেশি।

### Q4. What is the difference between OCR-based systems and our OCR-free system?
- **English:** Traditional OCR systems work in two separate stages: an external OCR engine first converts the image into plain text, and a parser only sees that text—so if faded ink causes an early mistake, the second stage can never see the image again to fix it. Our system is OCR-free: the Vision-Language Model looks directly at raw receipt pixels and outputs structured JSON in one unified step.
- **বাংলা:** পুরোনো OCR সিস্টেমে চোখ আর মস্তিষ্ক আলাদা—আগে OCR অক্ষর পড়ে টেক্সট বানায়, পরের ধাপ আর ছবি দেখতে পায় না। তাই প্রথম ধাপে `$8.20` ভুল করে `58.20` হয়ে গেলে আর ঠিক করা যায় না। আমাদের সিস্টেম OCR-Free—মডেল সরাসরি ছবি দেখেই কনটেক্সট বুঝে সঠিক JSON দেয়।

### Q5. If other models like Donut or base Qwen2.5-VL are also OCR-free, what makes YOUR system different?
- **English:** Four things make ours distinct: (1) unlike fixed-square models like Donut, our backbone keeps tall receipts in their native aspect ratio; (2) we wrap it in a guarded three-phase pipeline (Phase 1 visual restoration, Phase 2 synchronized 3-view spatial anchoring with 0.98% LoRA, and Phase 3 symbolic auditing + visual patch re-query); (3) unlike open-loop VLMs, our Phase 3 catches and fixes invalid fields automatically with zero regressions; and (4) unlike 30-second cloud LLMs, ours runs 100% offline in 11.12 seconds on one local GPU.
- **বাংলা:** অন্য OCR-Free মডেলের চেয়ে আমাদেরটা ৪ কারণে আলাদা: ১) লম্বা রিসিট চ্যাপ্টা হয় না; ২) শুধু র-মডেল নয়, আমাদের ৩-ফেজ স্পেশাল পাইপলাইন আছে; ৩) ভুল ফরম্যাট ধরলে Phase 3 নিজেই জুম করে ঠিক করে (Closed-loop); ৪) ক্লাউড LLM-এর মতো ৩০ সেকেন্ড লাগে না বা ডেটা বাইরে যায় না—১০০% অফলাইনে ১১.১২ সেকেন্ডে চলে।

### Q6. Why did you choose an open-weight local model instead of ChatGPT or a Cloud LLM API?
- **English:** Financial invoices contain confidential vendor pricing, tax IDs, and business addresses. Sending them to external cloud APIs creates privacy risks, ongoing per-page fees, slow latency (around 30 seconds per page in prior studies), and silent API version changes. A local 3B open-weight model keeps all data behind the company firewall.
- **বাংলা:** ইনভয়েসে কোম্পানির গোপন হিসাব ও ট্যাক্সের তথ্য থাকে—ক্লাউডে পাঠানো নিরাপদ নয়। তাছাড়া ক্লাউড API ধীর (পেজপ্রতি ~৩০ সেকেন্ড), খরচ লাগে, আর ভার্সন বদলে গেলে রেজাল্ট পাল্টে যায়। লোকাল মডেল সম্পূর্ণ অফলাইন ও নিরাপদ।

### Q7. Why did you pick `Qwen2.5-VL-3B-Instruct` as your primary backbone?
- **English:** It handles tall, narrow receipts natively without squashing text, shows strong pretrained document-reading ability, follows JSON formatting instructions reliably, and is compact enough (3.79B parameters) to fine-tune and deploy on a single 16 GB GPU.
- **বাংলা:** এটি লম্বা রিসিটের আসল অনুপাত ধরে রেখে পড়তে পারে, JSON ফরম্যাট ভালো বোঝে, এবং মাত্র ৩.৭৯ বিলিয়ন প্যারামিটার হওয়ায় একটা সাধারণ ১৬ জিবি GPU-তেই ট্রেইন ও রান করা যায়।

### Q8. What are your main research question and four hypotheses?
- **English:** Our Main Research Question asks whether a three-phase OCR-free multimodal framework can significantly beat zero-shot VLMs while reducing unseen-vendor layout bias. Our four testable hypotheses are:
  - **H1:** Zero-shot 3-view spatial cropping beats raw full-image prompting (`Cond B vs. A`) → **Rejected** (`p = 0.0251`).
  - **H2:** Multi-epoch LoRA fine-tuning on those 3 views beats unadapted cropping (`Cond C vs. B`) → **Strongly Supported** (`p < 0.0001`).
  - **H3:** Phase 3 symbolic auditing + patch re-query rescues structural errors with zero regressions (`Cond D vs. C`) → **99.83% specificity, 0 regressions, 1 rescue; bounded recall on 4-field SROIE** (`p = 1.0000`).
  - **H4:** Complete end-to-end pipeline beats the raw baseline and narrows vendor bias (`Cond D vs. A`) → **Strongly Supported** (`p = 0.00019`).
- **বাংলা:** আমাদের মূল প্রশ্ন: ৩-ফেজ OCR-Free সিস্টেম কি জিরো-শট মডেলকে হারিয়ে নতুন দোকানের বায়াস কমাতে পারে? এর ৪টি হাইপোথিসিস: H1 (জিরো-শট জুম — **রিজেক্টেড**), H2 (LoRA ট্রেনিং — **প্রমাণিত**), H3 (অডিট ও রি-কুয়েরি — **০ রিগ্রেশন ও ৯৯.৮৩% স্পেসিফিসিটি**), H4 (পুরো সিস্টেম বনাম বেসলাইন — **জোরালোভাবে প্রমাণিত**)।

### Q9. What is your main scientific contribution?
- **English:** Beyond reaching 96.47% Macro-F1 offline, we scientifically prove an important counter-intuitive finding: adding zoomed crops zero-shot actually *hurts* an unadapted VLM (RMSE explodes 11×), whereas pairing those exact crops with lightweight 0.98% LoRA unlocks massive gains on both seen and unseen vendors—and we honestly document the exact boundary of label-free verification on 4-field receipts.
- **বাংলা:** আমাদের বড় অবদান হলো: ১) অফলাইনে ৯৬.৪৭% F1 ও মাত্র ৫.৭৪% ভেন্ডর বায়াস অর্জন; ২) প্রমাণ করা যে ট্রেনিং ছাড়া জুম করলে VLM উল্টো ভুল করে (RMSE ১১ গুণ বাড়ে), কিন্তু ০.৯৮% LoRA দিলে ওটাই সবচেয়ে বড় শক্তি হয়ে ওঠে; ৩) ৪-ফিল্ড রিসিটে অডিটের আসল সীমা সৎভাবে তুলে ধরা।

### Q10. Why do you output JSON instead of normal plain text?
- **English:** Accounting and ERP software need fixed key-value fields (`company`, `date`, `address`, `total`). Structured JSON can be parsed automatically into databases without fragile manual text rules. Our system achieved **100.0% valid JSON** across all 347 test receipts.
- **বাংলা:** ERP বা অ্যাকাউন্টিং সফটওয়্যারে সরাসরি ডেটা ঢোকাতে নির্দিষ্ট ফরম্যাট লাগে। JSON সরাসরি ডেটাবেজে সেভ করা যায়—আমাদের ৩৪৭টা টেস্ট রিসিটের ১০০%-তেই নিখুঁত JSON এসেছে।

---

# PART 2: LITERATURE REVIEW & COMPARISON WITH PRIOR PAPERS (Q11–Q18)

### Q11. What are the five main reference papers you reviewed?
- **English:**
  1. **Krieger et al. (2023):** Tested 6 OCR-coupled models on 1,059 German invoices across seen vs. unseen vendors; proved severe Vendor Layout Bias (LayoutLM dropped `17.42%`, others dropped `32%–43%`).
  2. **Yashwant et al. (2025):** Compared open-source OCR (`Docling`, 63%) vs. Cloud LLM (`LlamaExtractor`, 94%) on 102 multilingual bills; showed cloud LLMs take 30 s/page and still make 5% math errors.
  3. **Saout et al. (2024):** Surveyed enterprise invoice extraction and highlighted missing accounting verification and cross-vendor robustness.
  4. **Arslan (2022):** Used foreground margin cropping + YOLOv5 + tuned Tesseract on Turkish bills (`94.74%` F1, `5.44%` CER), but relied on Turkish keyword rules.
  5. **Wang et al. (2026):** Showed preprocessing (scaling, thresholding, deskewing) boosted paper Chinese invoice OCR by `+20%`, but only did text reading without semantic extraction.
- **বাংলা:** আমরা ৫টি মূল পেপার পড়েছি: Krieger (নতুন ভেন্ডরে মডেল ফেইল করে), Yashwant (ক্লাউড LLM ধীর ও প্রাইভেসি রিস্ক আছে), Saout (ম্যাথ ভেরিফিকেশনের অভাব), Arslan (মার্জিন ক্রপিংয়ের গুরুত্ব কিন্তু কিওয়ার্ড-নির্ভর), এবং Wang (প্রি-প্রসেসিংয়ে +২০% উন্নতি কিন্তু শুধু OCR)।

### Q12. What research gap did you find from the literature?
- **English:** No prior study combined conservative image restoration, multi-view spatial anchoring, lightweight LoRA fine-tuning of a local OCR-free 3B VLM, and safety-gated symbolic post-processing—while testing every stage causally on a leakage-free seen-vs.-unseen vendor split.
- **বাংলা:** আগের কোনো গবেষণায় ছবি পরিষ্কার করা + স্পেশাল জুম + লোকাল ৩B OCR-Free VLM-এ LoRA + সেফটি-গেটেড অডিট—এই ৪টাকে একসাথে করে নতুন বনাম পুরোনো দোকানের আলাদা টেস্ট করা হয়নি।

### Q13. How does your system compare to LayoutLM, PICK, TRIE, LayoutLMv2, and LAMBERT on SROIE?
- **English:** Those earlier models require external OCR engines and were evaluated on unstratified SROIE splits where seen and unseen vendors are mixed. On our comparable seen-vendor (In-Sample) split, our OCR-free Condition D reaches **98.02% Macro-F1**—beating external-OCR LayoutLM (`95.24%`), PICK (`96.10%`), TRIE (`96.18%`), and LayoutLMv2 (`97.81%`), and nearly matching LAMBERT (`98.17%`) without using any OCR engine at all.
- **বাংলা:** আগের ওই মডেলগুলো আলাদা OCR ছাড়া চলে না আর ওরা নতুন-পুরোনো দোকান আলাদা করে টেস্ট করেনি। একই SROIE ডেটাসেটে আমাদের OCR-Free মডেল In-Sample-এ **৯৮.০২%** পেয়েছে—যা LayoutLM, PICK, TRIE, LayoutLMv2-এর চেয়ে বেশি এবং LAMBERT-এর (৯৮.১৭%) প্রায় সমান, তাও কোনো OCR ছাড়াই!

### Q14. Is it fair to compare your SROIE F1 directly against Krieger's German bills or Arslan's Turkish bills?
- **English:** No—different datasets have different languages and field counts, so we explicitly state in our thesis that cross-dataset F1 is contextual only. The fair operational comparisons are **Vendor Layout Bias Gap** (`5.74%` vs. `17.42%–43%`), **offline privacy & speed** (`11.12 s` offline vs. `30 s` cloud), and **same-dataset SROIE scores** (`98.02%` In-Sample).
- **বাংলা:** না, আলাদা দেশের ডেটাসেটের সরাসরি F1 তুলনা করা ঠিক নয়—আমরা সেটা থিসিসে সৎভাবে বলে দিয়েছি। তবে ভেন্ডর বায়াস গ্যাপ (`5.74%` বনাম `17.42%–43%`), স্পিড (`11.12s` বনাম `30s`), এবং একই SROIE বেঞ্চমার্ক তুলনা সম্পূর্ণ ন্যায্য।

### Q15. What is "Vendor Layout Bias" from Krieger et al. (2023)?
- **English:** It is the accuracy drop a model suffers when moving from stores it saw during training (In-Sample) to completely new stores it has never seen before (Out-of-Sample): $\Delta F1 = F1_{\text{in}} - F1_{\text{out}}$. A smaller gap means better real-world generalization.
- **বাংলা:** ট্রেইনিংয়ে দেখা পুরোনো দোকানের তুলনায় একদম নতুন অচেনা দোকানের রিসিটে মডেলের অ্যাকুরেসি যতটুকু কমে যায়, তাকেই Vendor Layout Bias বলে। এই গ্যাপ যত কম, মডেল তত ভালো।

### Q16. Why did coordinate-based models like LayoutLM lose 17%–43% on unseen vendors?
- **English:** Because they heavily memorize fixed `(x, y)` positions from training templates (e.g., "Total is always at the bottom-left"). When a new vendor puts the total somewhere else, coordinate patterns break. Our OCR-free VLM reads visual layout and accounting meaning together, keeping the gap down to just **5.74%**.
- **বাংলা:** ওগুলো রিসিটের নির্দিষ্ট লোকেশন মুখস্থ করে ফেলে। নতুন দোকানে জায়গা বদলে গেলেই ভুল করে। আমাদের VLM ছবি ও অর্থ একসাথে বোঝে, তাই গ্যাপ মাত্র **৫.৭৪%**!

### Q17. Why did Yashwant et al.'s Cloud LLM still have 5% math errors?
- **English:** Because generative language models predict numbers token by token without checking accounting rules. Adding a deterministic Phase 3 audit and visual re-query layer solves structural validation gaps without relying on an external cloud.
- **বাংলা:** জেনারেটিভ মডেল শুধু শব্দ/সংখ্যা অনুমান করে, হিসাব চেক করে না। আমাদের Phase 3 অডিট সেই জায়গাটাতে রুল-বেজড চেকিং যোগ করেছে।

### Q18. Why did you adopt Arslan's foreground cropping idea but NOT Wang et al.'s black-and-white binarization?
- **English:** Cropping dead scanner margins gives small digits much more pixel clarity (helping both OCR and VLMs). However, harsh black-and-white binarization works for old OCR engines but destroys smooth anti-aliased edges on thin thermal print that modern Vision Transformers need—so we keep clean RGB and enhance contrast gently instead.
- **বাংলা:** খালি সাদা মার্জিন কাটলে লেখা বড় ও স্পষ্ট হয়—তাই ওটা নিয়েছি। কিন্তু কড়া সাদা-কালো (Binarization) করলে আধুনিক VLM-এর জন্য অক্ষরের সূক্ষ্ম ধার নষ্ট হয়ে যায়, তাই আমরা রঙিন RGB রেখেই হালকা কনট্রাস্ট বাড়িয়েছি।

---

# PART 3: OUR THREE-PHASE METHODOLOGY EXPLAINED SIMPLY (Q19–Q30)

### Q19. Walk us through all three phases of your architecture (Fig. 2.1).
- **English:**
  - **Phase 1 — Image Pre-processing:** Removes wide empty borders, gently boosts faded thermal contrast, and straightens tilted scans while keeping clean RGB quality.
  - **Phase 2 — Multimodal VLM Pipeline:** Splits the cleaned receipt into three synchronized views (**Method 1: Spatial Anchoring**) and passes all three together into our LoRA-adapted `Qwen2.5-VL-3B` (**Method 2: VLM Extraction**) to produce structured JSON.
  - **Phase 3 — Post-processing:** Checks dates, totals, and completeness (**Method 3: Symbolic Audit**), zooms into any invalid field once to fix it (**Targeted Visual Patch Re-Query**), and formats everything into clean ISO 8601 (`YYYY-MM-DD`) JSON.
- **বাংলা:**
  - **Phase 1:** খালি বর্ডার কাটা, বাঁকা ছবি সোজা করা ও ফ্যাকাশে লেখা উজ্জ্বল করা।
  - **Phase 2:** পুরো ছবি + ওপরের জুম + নিচের জুম (৩টা ভিউ একসাথে) আমাদের LoRA-টিউনড VLM-এ দিয়ে JSON বের করা।
  - **Phase 3:** তারিখ/অঙ্ক ঠিক আছে কি না চেক করা, ভুল পেলে ওই অংশটা একবার জুম করে ঠিক করা, আর স্ট্যান্ডার্ড ISO 8601 JSON বানানো।

### Q20. What safety guards did you put inside Phase 1 Image Pre-processing?
- **English:** Three conservative safety guards: (1) margin cropping runs only if printed ink covers at least 15% of the scan, and always keeps a 2.5% safety border so no edge text is ever cut off; (2) contrast enhancement (CLAHE) runs mildly on brightness only so it never creates noisy halos; and (3) deskewing runs only when at least 3 near-horizontal text lines agree tightly (`0.5°–12°`), so diagonal "PAID" stamps never tilt an upright receipt.
- **বাংলা:** ৩টা সেফটি গার্ড আছে: ১) অন্তত ১৫% কালি না থাকলে ক্রপ করবে না আর সবদিকে ২.৫% সেফটি বর্ডার রাখবে যাতে লেখা না কাটে; ২) কনট্রাস্ট খুব হালকাভাবে শুধু উজ্জ্বলতায় বাড়ানো হয়; ৩) অন্তত ৩টা সোজা টেক্সট লাইন একমত না হলে ছবি ঘোরানো হয় না—তাই বাঁকা সিলমোহর (PAID stamp) দেখে সোজা রিসিট বাঁকা হয়ে যায় না।

### Q21. How does Phase 2 Spatial Anchoring (Method 1) work?
- **English:** Instead of cutting isolated blind pieces, we create a **synchronized 3-view tuple** from the cleaned receipt:
  - **View 1 (Full Canvas, 768 px):** Keeps global context so nothing near the middle is missed.
  - **View 2 (Top 0%–45%, 448 px):** Magnifies the Header and Store Address zone.
  - **View 3 (Bottom 45%–100%, 448 px):** Magnifies the Summary and Grand Total zone.
  All three views enter the model together in one single forward pass.
- **বাংলা:** আমরা রিসিটটাকে আলাদা টুকরো করে নষ্ট না করে একসাথে ৩টা ভিউ দিই: পুরো রিসিট (`768px`), ওপরের ৪৫% জুম (`Header/Address`), আর নিচের ৫৫% জুম (`Total`)। মডেল একই সাথে পুরো ছবি আর জুম করা ছবি দেখে উত্তর দেয়।

### Q22. What if a date or total is printed in an unusual spot outside 0–45% or 45–100%?
- **English:** Because **View 1 (the full uncropped receipt)** is ALWAYS included alongside View 2 and View 3 in the same prompt, nothing is ever hidden from the model even if a vendor prints a date in the middle or footer.
- **বাংলা:** যেহেতু পুরো রিসিট (`View 1`) সবসময় সাথেই থাকে, তাই কোনো তথ্য মাঝখানে বা অন্য জায়গায় থাকলেও মডেল সেটা সহজেই দেখতে পায়।

### Q23. What about the "Table Grid Boundary" in your methodology diagram?
- **English:** Our architecture maps all four universal invoice zones (Header, Buyer/Address, Table Grid 25%–85%, and Summary Totals). Because official SROIE v2 only labels 4 header/summary fields without itemized rows, the Table Grid zone is built into our design for direct extensibility to full B2B line-item invoices.
- **বাংলা:** আমাদের ডিজাইনে ইনভয়েসের ৪টা জোনই রাখা আছে। SROIE ডেটাসেটে আইটেম-টেবিলের লেবেল না থাকায় এখানে ৪টা ফিল্ড ইভালুয়েট হয়েছে, তবে ভবিষ্যতে B2B আইটেমাইজড বিলের জন্য টেবিল জোন রেডি আছে।

### Q24. Why did you keep decoding deterministic (greedy decoding) instead of random sampling?
- **English:** Financial extraction needs reproducibility—the same invoice must always produce the exact same accounting numbers. Turning off random sampling (`do_sample=False`) guarantees 100% identical outputs on every run.
- **বাংলা:** একই রিসিট দুবার স্ক্যান করলে যেন দুবার দুই রকম টাকা না দেখায়! তাই র‍্যান্ডম স্যাম্পলিং বন্ধ রেখে গ্রিডি ডিকোডিং করেছি যাতে প্রতিবার একদম একই ফলাফল আসে।

### Q25. How do you ensure 100% valid JSON output?
- **English:** First, our LoRA training teaches the model strict four-key JSON formatting. Second, a 3-tier deterministic parser reads direct JSON first, strips markdown fences if needed, and falls back to key extraction as a safety net. We log raw compliance separately—all 347 test scans produced 100% valid JSON.
- **বাংলা:** LoRA ট্রেনিংয়ের কারণে মডেল নিজেই একদম ঠিক JSON বানায়, আর তার ওপর ৩-ধাপের সেফটি পার্সার আছে। আমাদের ৩৪৭টা টেস্ট রিসিটেই ১০০% ভ্যালিড JSON পাওয়া গেছে।

### Q26. How does Phase 3 Symbolic Audit (Method 3) work without seeing test ground truth?
- **English:** It uses purely label-free rules: (1) **Calendar Integrity** verifies real Gregorian dates (1990–2030) while rejecting company registration numbers like `(1125830-V)`; (2) **Monetary Plausibility** strips currency signs (`RM`, `$`) and verifies valid positive totals; (3) **Completeness** catches empty or duplicate fields; and (4) **Accounting Conservation** checks `Subtotal + Tax − Discount = Total` (within `±0.05`) whenever itemized fields exist.
- **বাংলা:** টেস্টের আসল উত্তর না দেখেই এটি ৪টি লজিক্যাল নিয়ম চেক করে: আসল ক্যালেন্ডার তারিখ কি না (কোম্পানি রেজিস্ট্রেশন নম্বর বাদ দিয়ে), টাকার অঙ্ক পজিটিভ সংখ্যা কি না, কোনো ফিল্ড খালি কি না, আর সাবটোটাল/ট্যাক্স থাকলে যোগফল মেলে কি না।

### Q27. How does the Targeted Visual Patch Re-Query Loop prevent endless loops or making good answers worse?
- **English:** Two strict rules: (1) it is capped at **at most 1 retry** per flagged field, so latency stays bounded (`+0.02s` average); and (2) a **deterministic safety gate** accepts the new answer *only if* it passes every audit rule—otherwise the original output is kept. That guarantees **zero audit regressions**.
- **বাংলা:** ২টা কড়া নিয়ম আছে: ১) ভুল ধরলে সর্বোচ্চ **১ বারই** আবার জুম করে দেখবে; ২) নতুন উত্তরটা সব নিয়ম পাস করলেই কেবল নেবে, নাহলে পুরোনোটাই রাখবে। তাই ভালো উত্তর কখনো নষ্ট হয় না (`0` regressions)।

### Q28. Why do you convert dates to ISO 8601 (`YYYY-MM-DD`) in Phase 3?
- **English:** Raw receipts mix formats like `11/01/2016`, `15-03-18`, and `15 MAR 2018`, which confuse databases (day vs. month ambiguity). Standardizing to `YYYY-MM-DD` and 2-decimal currency makes outputs immediately ERP-ready.
- **বাংলা:** রিসিটে তারিখের নানা ফরম্যাট থাকে (`DD/MM/YY`, `15 MAR 2018`), যা ডেটাবেজে ঝামেলা করে। ISO 8601 (`YYYY-MM-DD`) আর দুই দশমিকের সংখ্যা করলে সরাসরি ERP সফটওয়্যারে নেওয়া যায়।

### Q29. Why didn't `Subtotal + Tax = Total` fire on SROIE?
- **English:** Because official ICDAR 2019 SROIE v2 ground truth only has 4 fields (`company`, `date`, `address`, `total`)—it has no itemized rows, subtotals, or tax annotations. So we unit-tested the arithmetic law in software and transparently logged it as `not_applicable_4field_sroie` during SROIE evaluation.
- **বাংলা:** SROIE ডেটাসেটে শুধু ৪টা ফিল্ড আছে—সাবটোটাল বা ট্যাক্সের আলাদা লেবেল নেই। তাই আমরা অঙ্কের নিয়মটা সফটওয়্যারে টেস্ট করে রেখেছি আর SROIE-তে সৎভাবে নোট করে দিয়েছি যে ওখানে ওটা প্রযোজ্য নয়।

### Q30. What is your secondary model (`Qwen3-VL-4B-Instruct`) doing in the thesis?
- **English:** It is strictly an isolated, zero-shot qualitative sanity check on 5 sample receipts (after completely unloading our primary model from GPU memory). It is never mixed into our primary tables—and it showed that even a larger 4.44B zero-shot model still struggles with domain formatting and faded digits compared to our fine-tuned 3B model.
- **বাংলা:** এটা শুধু ৫টা রিসিটে আলাদা একটা জিরো-শট চেক (মূল টেবিলে মেশানো হয়নি)। এতে দেখা গেছে, বড় ৪.৪৪B মডেলও ফাইন-টিউন ছাড়া আমাদের টিউন করা ৩B মডেলের মতো ডোমেইন ফরম্যাট ধরতে পারে না।

---

# PART 4: DATASET, VENDOR SPLIT & DATA LEAKAGE (Q31–Q37)

### Q31. Tell us about your dataset (ICDAR 2019 SROIE v2).
- **English:** It is the standard public benchmark for scanned retail receipts, containing **973 documents** total: **626** official training receipts and **347** locked test receipts, each annotated with `company`, `date`, `address`, and `total`.
- **বাংলা:** এটি রিসিট এক্সট্র্যাকশনের স্ট্যান্ডার্ড পাবলিক ডেটাসেট—মোট **৯৭৩টি** রিসিট (`626` ট্রেনিং + `347` টেস্ট), প্রতিটিতে ৪টি করে লেবেল আছে।

### Q32. How did you split the dataset to prevent data leakage?
- **English:** Following Krieger et al. (2023), we created a vendor key from the first 10 alphanumeric letters of each merchant name. We split the 626 training scans into **532 Train** (198 vendors) and **94 Validation** (53 vendors). Then we divided the locked 347 test scans into **253 In-Sample** (66 vendors seen in training) and **94 Out-of-Sample** (79 completely unseen long-tail vendors) with **zero vendor leakage**.
- **বাংলা:** দোকানের নামের প্রথম ১০ অক্ষর দিয়ে ভেন্ডর চাবি বানিয়েছি। ৬২৬টি ট্রেনিং থেকে **৫৩২টি Train** ও **৯৪টি Validation** করেছি। আর ৩৪৭টি টেস্টকে ভাগ করেছি: **২৫৩টি চেনা দোকান (In-Sample)** এবং **৯৪টি একদম অচেনা নতুন দোকান (Out-of-Sample)**—যাতে কোনো ভেন্ডর লিকেজ না থাকে।

### Q33. Why is separating Seen and Unseen vendors so important?
- **English:** If the same supermarket chain appears in both training and testing, a model can score 98% just by memorizing that chain's layout. Testing on 94 unseen merchants proves our model genuinely understands invoices even from brand-new suppliers.
- **বাংলা:** একই সুপারশপের রিসিট ট্রেনিং ও টেস্ট দুই জায়গায় থাকলে মডেল লেআউট মুখস্থ করে বেশি নম্বর পায়। ৯৪টা একদম অচেনা দোকানে টেস্ট করায় প্রমাণ হয়েছে আমাদের মডেল সত্যিকারের নতুন রিসিটও পড়তে পারে।

### Q34. What did your dataset audit (Fig. 2.4) discover?
- **English:** Near-100% field completeness across all four keys, plus a big length asymmetry: company names average 15–35 characters, whereas multi-line store addresses span 55–110 characters—which explains why addresses have lower strict exact match than short fields like totals.
- **বাংলা:** অডিটে দেখা গেছে সব ফিল্ড প্রায় ১০০% পূর্ণ, তবে কোম্পানির নাম ছোট (১৫–৩৫ অক্ষর) আর ঠিকানা অনেক বড় (৫৫–১১০ অক্ষর)—তাই ঠিকানায় একটা কমা/স্পেস এদিক-সেদিক হলেই strict exact match কমে যায়।

### Q35. Why did you keep the 347 test receipts strictly locked during training?
- **English:** To prevent test contamination. All hyperparameter tuning and early-stopping decisions used only the 94 validation receipts; the 347 test receipts were touched only once for final evaluation.
- **বাংলা:** টেস্ট রেজাল্ট যেন ১০০% নিরপেক্ষ থাকে! মডেল সিলেকশন ও আর্লি স্টপিং শুধু ৯৪টি ভ্যালিডেশন রিসিট দেখে করা হয়েছে—৩৪৭টি টেস্ট রিসিট ট্রেনিংয়ে কখনোই দেখানো হয়নি।

### Q36. Why did you evaluate all five conditions on the EXACT same 347 test receipts?
- **English:** That creates a fair **paired experiment**—every difference in accuracy comes strictly from the component we turned on or off, not from getting easier or harder receipts.
- **বাংলা:** একই ৩৪৭টি রিসিটে ৫টি ধাপ টেস্ট করায় (Paired Experiment) একদম নিশ্চিতভাবে বলা যায় কোন ফিচারটা যোগ করায় কতটুকু উন্নতি বা অবনতি হলো।

### Q37. How did you guarantee identical base weights across zero-shot and fine-tuned runs?
- **English:** We loaded the primary model once and used PEFT's adapter-disable switch (`disable_adapter()`) to run Conditions A, B0, and B on the exact same base weights before enabling the Epoch 2 LoRA adapter for Conditions C and D.
- **বাংলা:** একই লোড করা বেস মডেলে অ্যাডাপ্টার অফ রেখে Cond A, B0, B চালিয়েছি আর অ্যাডাপ্টার অন করে Cond C, D চালিয়েছি—ফলে তুলনাটা শতভাগ নিখুঁত হয়েছে।

---

# PART 5: TRAINING, LoRA & EARLY STOPPING (Q38–Q44)

### Q38. What is LoRA, and why did you fine-tune only 0.98% of the model?
- **English:** LoRA (Low-Rank Adaptation) freezes the entire 3.79B pretrained model and adds small trainable adapter layers (`rank = 16, alpha = 32, dropout = 0.10`) to the language decoder—updating only **37.15 million parameters (0.98%)**. Full fine-tuning would need over 60 GB of GPU memory and would quickly overfit on just 532 training receipts.
- **বাংলা:** LoRA-তে মূল ৩.৭৯ বিলিয়ন ওয়েট ফ্রিজ রেখে শুধু ছোট অ্যাডাপ্টার লেয়ার (**০.৯৮% প্যারামিটার**) ট্রেইন করা হয়। পুরো মডেল ট্রেইন করতে ৬০+ জিবি VRAM লাগত আর মাত্র ৫৩২টা রিসিটে ওভারফিট হয়ে যেত।

### Q39. Why did you freeze the Vision Encoder and only adapt the Language Decoder?
- **English:** Qwen2.5-VL's Vision Encoder was already pretrained on millions of documents and scenes—it already knows how to see letters and digits. Updating only the 7 language decoder projections (`q, k, v, o, gate, up, down`) keeps that universal visual skill intact while teaching the model multi-view fusion and strict JSON formatting.
- **বাংলা:** মডেলের চোখ (Vision Encoder) আগেই লক্ষ লক্ষ ডকুমেন্ট দেখে অক্ষর চেনা শিখে আছে—ওটা বদলালে শুধু SROIE-এর কালিতে ওভারফিট হয়ে যেত। তাই চোখ ফ্রিজ রেখে শুধু ভাষা বোঝার ৭টি প্রজেকশন লেয়ারে LoRA দিয়েছি।

### Q40. What is assistant-only loss masking, and why did it matter?
- **English:** During training, each input has hundreds of image tokens and instruction words, while the JSON answer is only ~60 tokens. Masking out the prompt and image tokens forces 100% of learning to focus strictly on predicting accurate JSON values instead of memorizing the prompt text.
- **বাংলা:** ট্রেনিংয়ের সময় প্রম্পট আর ছবির টোকেন বাদ দিয়ে শুধু আউটপুট JSON-এর ওপর লস হিসাব করা হয়—ফলে মডেল ১০০% মনোযোগ দিয়ে শুধু সঠিক ডেটা বের করাই শেখে।

### Q41. How did you train a 3.79B model on a free 14.56 GB Kaggle T4 GPU without running out of memory?
- **English:** We combined four memory-saving techniques: (1) keeping frozen base weights in half precision (FP16, ~7.5 GB); (2) keeping only the 0.98% LoRA weights in full precision (FP32, ~0.6 GB) with dynamic loss scaling (`GradScaler`) to stop NaN crashes; (3) micro-batch size 1 with 8-step gradient accumulation (effective batch size 8); and (4) gradient checkpointing—keeping peak memory under 12 GB.
- **বাংলা:** ৪টা স্মার্ট টেকনিক দিয়েছি: বেস ওয়েট FP16-এ (মেমোরি অর্ধেক), শুধু ০.৯৮% LoRA ওয়েট FP32 + `GradScaler`-এ (NaN ক্র্যাশ আটকাতে), ১টা করে ছবি দিয়ে ৮ স্টেপ মিলিয়ে আপডেট (Batch Size 8), এবং গ্রেডিয়েন্ট চেকপয়েন্টিং—তাতে ১২ জিবি VRAM-এর ভেতরেই ট্রেনিং চলেছে।

### Q42. Why did you stop training at Epoch 4 and restore **Epoch 2**?
- **English:** Look at our training curves (Fig. 3.1): at **Epoch 2**, validation loss hit its lowest point (**0.0365**) and validation Macro-F1 peaked at **98.96%** (matching training loss `0.0335`—ideal balance). In Epochs 3 and 4, training loss kept dropping (`0.0154 → 0.0078`) while validation loss rose (`0.0388 → 0.0431`)—textbook overfitting! Early stopping (`patience = 2`) caught this automatically and restored the best Epoch 2 weights.
- **বাংলা:** Epoch 2-এ ভ্যালিডেশন লস সবচেয়ে কম ছিল (**0.0365**) আর F1 ছিল সর্বোচ্চ (**98.96%**)। কিন্তু Epoch 3 ও 4-এ ট্রেনিং লস কমলেও ভ্যালিডেশন লস বাড়তে থাকে—অর্থাৎ মডেল মুখস্থ (overfit) করা শুরু করেছিল! তাই Early Stopping অটোমেটিক Epoch 4-এ থামিয়ে সেরা **Epoch 2** রিস্টোর করেছে।

### Q43. How long did training take?
- **English:** Each epoch took ~50 minutes (67 steps/epoch). Total runtime for all 4 epochs was **200.3 minutes (~3.3 hours)** on Kaggle T4, and the optimal Epoch 2 model was already reached in just **99.5 minutes**.
- **বাংলা:** প্রতি ইপকে ~৫০ মিনিট লেগেছে। মোট ৪ ইপকে ২০০ মিনিট (~৩.৩ ঘণ্টা), আর আমাদের সেরা Epoch 2 মাত্র ১০০ মিনিটেই তৈরি হয়ে গিয়েছিল।

### Q44. Why did you feed the exact same 3 views during BOTH training and testing?
- **English:** That is called **train–test parity**. Because we fine-tuned LoRA on the exact `[Full, Top 45%, Bottom 55%]` three-view layout, the model learned precisely how to combine global context with zoomed header and total views at test time.
- **বাংলা:** ট্রেনিং আর টেস্টে একদম একই ৩-ভিউ ছবি দেওয়ায় (Train–Test Parity) মডেল ঠিকঠাক শিখেছে কীভাবে বড় ছবি আর জুম করা ছবি মিলিয়ে সঠিক উত্তর বের করতে হয়।

---

# PART 6: EXPERIMENTAL RESULTS, ABLATION & THE BIG COND B SURPRISE (Q45–Q53)

### Q45. Explain your five-tier ablation study (Cond A → Abl B0 → Cond B → Cond C → Cond D).
- **English:** We turned on one module at a time on all 347 test scans:
  1. **Cond A (Raw Base):** `92.50%` F1, `41.21%` doc exact, `4.509` RMSE — raw zero-shot baseline.
  2. **Abl B0 (+Phase 1 Prep):** `93.66%` F1 (`+1.16%`), `3.605` RMSE — proves image cleaning alone helps for free (`+0.15s`).
  3. **Cond B (+Zero-Shot 3-View Spatial):** drops to `91.79%` F1, RMSE jumps to `49.41` — proves unadapted multi-crop confuses a zero-shot VLM.
  4. **Cond C (+Epoch 2 LoRA):** surges to `96.40%` F1 (`+4.61%`), `51.30%` doc exact, `0.730` RMSE — massive domain adaptation gain.
  5. **Cond D (+Phase 3 Audit & Normalization):** peaks at **`96.47%` F1**, **`51.59%` doc exact**, **`0.730` RMSE** (`0.121` unseen), **`99.42%` ACPR**, **`100%` JSON**.
- **বাংলা:** একেকটা অংশ অন করে দেখেছি: খালি বেস `92.50%` → ছবি পরিষ্কার (`B0`) `93.66%` → ট্রেনিং ছাড়া জুম (`B`) কমে `91.79%` (RMSE `49.41`) → LoRA (`C`) লাফিয়ে `96.40%` → ফুল পাইপলাইন (`D`) সর্বোচ্চ **`96.47%`**!

### Q46. Why did Condition B DROP in accuracy and explode to 49.41 RMSE? Isn't that a failure?
- **English:** Not a failure—it is actually one of our strongest scientific findings! An unadapted VLM has never been trained to fuse three overlapping crops of the same receipt, so it gets confused by repeated numbers across views and accidentally puts GST IDs, phone numbers, or cash-tendered bills into the `total` field (causing Out-of-Sample RMSE to spike to `93.38`). The moment LoRA trains on those exact 3 views (Cond C), RMSE collapses by **98.5%** down to `0.730` (`0.121` Out-of-Sample)! This proves spatial cropping and LoRA are **complementary**: crops provide clear pixels, and LoRA provides cross-view attention routing.
- **বাংলা:** এটা ব্যর্থতা নয়, বরং আমাদের সবচেয়ে দামি বৈজ্ঞানিক আবিষ্কার! ট্রেনিং ছাড়া ৩টা ওভারল্যাপিং ছবি দিলে মডেল একই সংখ্যা দুবার দেখে কনফিউজ হয়ে GST নম্বর বা ক্যাশ টাকাকে Total লিখে দেয় (তাই RMSE `49.41` হয়ে যায়)। কিন্তু LoRA ট্রেইন করলেই (Cond C) ওটা ৯৮.৫% কমে `0.730` (আর নতুন দোকানে `0.121`) হয়ে যায়! অর্থাৎ জুম আর LoRA একে অপরের পরিপূরক।

### Q47. What should a company do if they have NO labeled training data at all?
- **English:** Our ablation gives a direct practical answer: deploy **Ablation B0 (Phase 1 pre-processing alone)** for an instant `+1.16%` F1 boost and `20%` lower RMSE with zero training—and avoid multi-crop prompting until you have ~500 labeled bills for LoRA fine-tuning.
- **বাংলা:** ট্রেনিং ডেটা না থাকলে শুধু **Phase 1 (Ablation B0)** ব্যবহার করলেই বিনা ট্রেনিংয়ে `+1.16%` F1 ও `20%` কম ভুল পাওয়া যাবে; আর ৫০০টা লেবেলড বিল থাকলেই LoRA চালিয়ে পুরো সিস্টেম (`96.47%`) ব্যবহার করা যাবে।

### Q48. How did each of the four fields perform in Condition D?
- **English:**
  - **Date:** `97.98%` F1 (`93.08%` strict exact match; unseen gap only `3.07%`).
  - **Total:** `96.25%` F1 (`94.52%` strict exact match; unseen gap only `2.16%`, unseen RMSE `0.121`).
  - **Address:** `96.25%` F1 (`61.10%` strict exact match — LoRA lifted strict address match by `+15.85%`; 121 of 135 non-exact addresses are near-matches differing by a comma or space).
  - **Company:** `95.39%` F1 (`98.81%` seen vs. `86.17%` unseen — gap `12.64%`).
- **বাংলা:** Date (`97.98%`) ও Total (`96.25%`, exact `94.52%`) প্রায় পারফেক্ট। Address-এ F1 `96.25%`, কিন্তু বড় স্ট্রিং হওয়ায় কমা/স্পেসের জন্য strict exact `61.10%`। শুধু অচেনা দোকানের Company-তে `86.17%`—যেখানে আসল চ্যালেঞ্জ।

### Q49. Why is Out-of-Sample Company F1 lower (`86.17%`) than Total (`94.68%`) or Date (`95.74%`)?
- **English:** Not because of bad OCR or faded print—our error forensics show the unseen receipts often print BOTH a big storefront brand logo (or mall name) AND a small registered corporate name (`SDN BHD`). Without having seen that vendor before, choosing which one the annotator picked as `company` is naturally ambiguous—even while our model extracted their exact totals and dates 100% right!
- **বাংলা:** কালি ঝাপসা বলে নয়—অনেক নতুন রিসিটে দোকানের বড় ব্র্যান্ড লোগো আর নিচে ছোট করে লিগ্যাল কোম্পানি নাম (`SDN BHD`) দুটোই থাকে। নতুন দোকানে কোনটা গ্রাউন্ড-ট্রুথ হিসেবে নেওয়া হয়েছে, সেই অস্পষ্টতার জন্যই শুধু নামের ক্ষেত্রে সামান্য গ্যাপ থাকে—যদিও ওই রিসিটগুলোর তারিখ আর টাকা আমাদের মডেল ১০০% ঠিক পড়েছে!

### Q50. Why did Document All-Fields Exact Accuracy stay at `51.59%` when Macro-F1 is `96.47%`?
- **English:** Because Document Exact requires **all four fields simultaneously** to match character-for-character—including 80-character Malaysian addresses! Even a single missing comma in an address turns a 4-field receipt from exact to non-exact. On seen vendors, strict 4/4 exactness reaches `59.68%` (up from `41.21%` baseline overall), while `94.52%` of totals and `93.08%` of dates are strictly exact.
- **বাংলা:** চারটা ফিল্ডের একটাতে—বিশেষ করে ৮০-১০০ অক্ষরের ঠিকানায়—একটা কমা বা স্পেস বাদ পড়লেই পুরো ডকুমেন্ট strict exact থেকে বাদ পড়ে। তবে শুধু টাকা (`94.52%`) আর তারিখ (`93.08%`) প্রায় সবই একদম নিখুঁত!

### Q51. Look at Table 3.6 (Error Taxonomy): Why did "Date Superficial Format Difference Only" jump from `36` to `322`? Isn't that an error?!
- **English:** Great catch—that is NOT an error! It actually proves Phase 3 ISO 8601 standardization worked across the dataset. Raw SROIE ground truth uses mixed formats like `11/01/2016` or `15 MAR 2018`, whereas Condition D converts every valid date into clean `YYYY-MM-DD`. Actual semantic date errors remained very low (`24` receipts, `6.9%`), while every real error dropped sharply (wrong totals `-54%`, wrong addresses `-65%`, wrong companies `-59%`).
- **বাংলা:** ওটা কোনো ভুল নয়—বরং প্রমাণ করে আমাদের Phase 3 ঠিকমতো কাজ করেছে! মূল রিসিটে তারিখ `11/01/2016` ছিল, আমাদের মডেল সেটাকে স্ট্যান্ডার্ড `2016-01-11` (ISO 8601) বানিয়েছে, তাই শুধু ফরম্যাটটা আলাদা দেখিয়েছে। আসল ভুলগুলো সব ৫০%–৬৫% কমেছে!

### Q52. What about speed and latency? Is `11.12` seconds per receipt practical?
- **English:** Yes! On a single modest Tesla T4 GPU completely offline, `11.12 s/receipt` equals **5.40 receipts/minute**, or over **7,700 invoices per GPU-day**—which is **2.7× faster** than closed cloud LLM parsers (30 s/page in Yashwant et al.) with zero API fees and full privacy. Also, Phase 3 auditing adds only `0.018 seconds` (`0.18%`) on average.
- **বাংলা:** অবশ্যই প্র্যাকটিক্যাল! একটা সাধারণ T4 GPU-তে অফলাইনে মিনিটে ৫.৪০টি, অর্থাৎ দিনে **৭,৭০০+ ইনভয়েস** প্রসেস করা যায়—যা ক্লাউড LLM-এর (৩০ সেকেন্ড) চেয়ে প্রায় **৩ গুণ দ্রুত**, একদম ফ্রি ও প্রাইভেট।

### Q53. How did Phase 3 perform statistically (Hypothesis H3)?
- **English:** Because Condition C was already `99.14%` syntactically valid (only 3 flagged fields out of 1,388), Phase 3 achieved **`99.83%` specificity** and **`0` regressions**, rescuing receipt `X51006619704` (`10/2000 → 2016-01-11`). Its `0.45%` recall (`p = 1.0000`) honestly demonstrates a fundamental truth: single-field rules catch impossible formats with near-100% safety, but catching a plausible misread digit (`436.20 → 438.20`) requires itemized subtotal/tax annotations.
- **বাংলা:** Cond C আগেই ৯৯.১৪% ঠিক ছিল, তাই মাত্র ৩টা ফিল্ড ফ্ল্যাগ হয়েছে। Phase 3-এর স্পেসিফিসিটি **`99.83%`** এবং **`0` রিগ্রেশন**, আর `X51006619704` রিসিটটা বাঁচিয়েছে। তবে আইটেম-রো ছাড়া `436.20 → 438.20`-এর মতো দেখতে-সঠিক ভুল ধরা সম্ভব নয়—এটা আমরা সৎভাবে প্রমাণ করেছি।

---

# PART 7: EVALUATION METRICS, STATISTICS & REAL CASE STUDIES (Q54–Q61)

### Q54. Why did you use 10 metrics instead of just F1-score?
- **English:** Because F1 alone hides real accounting risks. For example, Condition B had almost the same Character Error Rate (`6.26%`) as Condition A (`6.39%`), yet its monetary RMSE exploded **11×** (`4.509 → 49.41`)! Reporting NES F1, Strict Exact Match, Document Exact, CER, MAE/RMSE, ACPR, JSON Valid Rate, and Vendor Bias Gap gives a complete, honest audit.
- **বাংলা:** শুধু F1 বা CER দেখলে বড় বিপদ লুকিয়ে থাকতে পারে—যেমন Cond B-তে CER প্রায় একই থাকলেও টাকার RMSE ১১ গুণ বেড়ে গিয়েছিল! তাই আমরা একসাথে ১০টা মেট্রিক দিয়ে পুরো ছবিটা দেখিয়েছি।

### Q55. Explain NES Macro-F1 (`τ = 0.80`) vs. Strict Exact Match (EM) simply.
- **English:** **Normalized Edit Similarity (NES)** measures how close the predicted text is to ground truth on a 0-to-1 scale (1.0 = exact match). **NES F1 (`τ = 0.80`)** counts an extraction as correct if it is at least 80% character-similar (forgiving a missing comma in a 90-character address). **Strict Exact Match (EM)** demands 100% exact equality after formatting normalization.
- **বাংলা:** **NES F1 (`≥ 0.80`)** মানে অক্ষরের মিল অন্তত ৮০% হলেই সঠিক (বড় ঠিকানায় একটা কমা বাদ পড়লেও ক্ষমা করে)। আর **Strict Exact Match** মানে ১০০% হুবহু মিলতে হবে।

### Q56. What is the difference between MAE and RMSE for monetary totals?
- **English:** **MAE** is the average dollar/ringgit error per receipt (`0.080` in Cond D; `0.023` on unseen vendors). **RMSE** squares errors first, so it heavily punishes big outlier mistakes—that's why Condition B's bad total hallucinations spiked RMSE to `49.41`, while Condition D crushed it down to `0.730` (`0.121` unseen).
- **বাংলা:** **MAE** হলো গড় টাকার ভুল (আমাদের মাত্র `0.080`), আর **RMSE** বড় ভুলগুলোকে অনেক বেশি শাস্তি দেয়—তাই Cond B-র বড় ভুলটা RMSE-তে (`49.41`) ধরা পড়েছে, যেটা আমাদের Cond D-তে নেমে **`0.730`** (নতুন দোকানে `0.121`) হয়েছে।

### Q57. Why did you use Bootstrap 95% CIs, McNemar's test, and Wilcoxon's test instead of a normal t-test?
- **English:** Document F1 scores are squeezed between 0 and 1 and heavily skewed near 1.0, so they break the bell-curve (normal distribution) assumption of a t-test. **Bootstrap (1,000 resamples)** gives distribution-free confidence intervals, **McNemar's test** tests paired 4/4 exact wins vs. losses on the exact same receipts, and **Wilcoxon** tests paired continuous score improvements.
- **বাংলা:** F1 স্কোর ০ থেকে ১-এর মধ্যে থাকে এবং বেল-কার্ভ (Normal) হয় না, তাই সাধারণ t-test এখানে ভুল হবে। এজন্য নন-প্যারামেট্রিক Bootstrap CI, McNemar (পাস-ফেল জোড়া টেস্ট) এবং Wilcoxon (কন্টিনিউয়াস স্কোর টেস্ট) ব্যবহার করেছি।

### Q58. Explain the paired McNemar result (`62` recoveries vs. `26` regressions, `p = 0.00019`).
- **English:** Across all 347 test receipts comparing Raw Baseline (Cond A) vs. Full Pipeline (Cond D): `117` passed under both, `142` missed strict 4/4 under both (mostly tiny address punctuation), and on the `88` receipts where the two models disagreed, Condition D fixed **62** receipts vs. **26** regressions—a 2.38× win ratio with high statistical significance (`p = 0.00019`, far below `0.05`).
- **বাংলা:** ৩৪৭টা রিসিটে যেখানে Cond A আর Cond D-র উত্তর আলাদা হয়েছে (`88`টা), সেখানে আমাদের Cond D **৬২টা** রিসিট পুরোপুরি ঠিক করেছে মাত্র ২৬টার বিপরীতে—এটা কাকতালীয় নয়, পরিসংখ্যানগতভাবে প্রমাণিত (`p = 0.00019`)।

### Q59. Give ONE concrete real receipt where Phase 3 saved the answer.
- **English:** Receipt **`X51006619704`** (`MR. D.I.Y. (M) SDN BHD`): Raw Condition A hallucinated `'10/10/2000'`, Condition C output the invalid fragment `'10/2000'`, Phase 3 Calendar Integrity immediately flagged it, and a single targeted visual patch re-query recovered the exact date **`2016-01-11`**, turning the receipt into a 4/4 strict exact match.
- **বাংলা:** রিসিট **`X51006619704`**: বেস মডেল তারিখ ভুল লিখেছিল `10/10/2000`, LoRA লিখেছিল অসম্পূর্ণ `10/2000`—আমাদের Phase 3 অডিট সাথে সাথে ভুল ধরে জুম করে সঠিক তারিখ **`2016-01-11`** উদ্ধার করে!

### Q60. Give ONE real receipt where optical recovery worked, and ONE where even all models failed.
- **English:**
  - **Optical Win (`X51005433518`):** Raw Condition A misread `$8.20` as `58.20` (confusing `$` with `5`), whereas Condition D read exact **`8.20`**.
  - **Physical Limit (`X51005200931`):** Thermal ink wear on the digit `6` in `436.20` makes it look visually identical to `8`—so Condition A, Condition D, and even the larger 4.44B `Qwen3-VL-4B` all predicted `438.20`.
- **বাংলা:** `X51005433518`-এ `$8.20`-কে বেস মডেল `58.20` পড়েছিল, আমাদের মডেল ঠিক করে `8.20` পড়েছে। আর `X51005200931`-এ কালি মুছে `6` একদম `8`-এর মতো হয়ে যাওয়ায় আমাদের মডেল ও বড় `Qwen3-VL-4B` সবাই `438.20` পড়েছে—এটা কাগজের ফিজিক্যাল লিমিট।

### Q61. What does the Confusion Matrix (Fig. 3.6) tell us?
- **English:** Across all `1,388` test fields (`347 × 4`), Condition D achieves **`1,167` strict exact matches**, **`172` high-similarity near matches** (mostly address punctuation), only **`49` genuine wrong values** (down 52% from `102` in Cond A), and **`0` missing/empty fields**.
- **বাংলা:** ১,৩৮৮টা ফিল্ডের মধ্যে ১,১৬৭টা হুবহু মিলেছে, ১৭২টা প্রায়-সঠিক (মূলত ঠিকানার কমা/স্পেস), আসল ভুল কমে অর্ধেক হয়ে মাত্র ৪৯টা, আর খালি ফিল্ড **`0`**!

---

# PART 8: TOUGH EXTERNAL EXAMINER TRAP QUESTIONS, LIMITATIONS & FUTURE WORK (Q62–Q72)

### Q62. [TRAP] Did you achieve 0% arithmetic error?
- **English:** **No!** We explicitly never claim 0% arithmetic error. Condition D reaches `99.42%` ACPR (`100%` on unseen vendors) and `0.080` MAE, while `18` receipts still have numeric total errors (such as thermally faded `436.20 → 438.20`) because SROIE lacks itemized rows to cross-check sums.
- **বাংলা:** **না!** আমরা কখনো `0%` এরর দাবি করিনি। আমাদের ACPR `99.42%`, আর ১৮টা রিসিটে ফ্যাকাশে কালির কারণে টাকার ভুল আছে কারণ SROIE-তে সাবটোটাল/আইটেম রো নেই। (এই সৎ উত্তর এক্সটার্নাল স্যার খুব পছন্দ করেন!)

### Q63. [TRAP] If Phase 3 only rescued 1 receipt (`p = 1.0000`), why keep Phase 3 at all?
- **English:** Three reasons: (1) it costs virtually nothing—only **0.018 seconds** (`0.18%` latency); (2) it guarantees **zero regressions** (`99.83%` specificity) and delivers **100% standardized ISO 8601 dates & clean decimals** needed by ERP databases; and (3) on real corporate B2B invoices that contain Subtotal, Tax, and line items, its built-in conservation law (`Subtotal + Tax − Discount = Total`) activates directly to catch single-digit numeric errors.
- **বাংলা:** ৩ কারণে Phase 3 জরুরি: ১) বাড়তি সময় লাগে মাত্র `0.018` সেকেন্ড; ২) `0` রিগ্রেশনে ERP-র জন্য ১০০% স্ট্যান্ডার্ড ISO 8601 তারিখ ও ডেসিমাল দেয়; ৩) রিয়েল B2B ইনভয়েসে সাবটোটাল-ট্যাক্স থাকলে এর ম্যাথ রুল সরাসরি ভুল ধরতে পারবে।

### Q64. [TRAP] Your Condition B got worse than Condition A! Doesn't that prove your Spatial Anchoring is useless?
- **English:** Quite the opposite! Comparing Ablation B0 (`93.66%`) → Condition B (`91.79%`) → Condition C (`96.40%`) proves that Spatial Anchoring is *harmful zero-shot* but *transformative once aligned with LoRA*. Documenting negative ablations honestly is a hallmark of rigorous science.
- **বাংলা:** একদমই না—এটা প্রমাণ করে জিরো-শট অবস্থায় জুম কাজ করে না, কিন্তু LoRA ট্রেনিংয়ের সাথে মিললে ওটাই `96.40%` F1 এনে দেয়। নেগেটিভ রেজাল্ট না লুকিয়ে ব্যাখ্যা করাটাই আসল গবেষণা।

### Q65. [TRAP] Why didn't you fine-tune a bigger 7B or 72B model, or Qwen3-VL-4B?
- **English:** Our goal was an accessible, offline, single-GPU enterprise system runnable on commodity 16 GB hardware (like Kaggle T4). Fine-tuning a 7B+ VLM on multi-view images exceeds 16 GB VRAM without heavy quantization, and our 5-receipt sanity check showed even zero-shot `Qwen3-VL-4B` didn't beat our adapted 3B model on domain formatting.
- **বাংলা:** আমাদের লক্ষ্য ছিল সাধারণ ১৬ জিবি GPU-তে ১০০% অফলাইন সমাধান দেওয়া। ৭B+ মডেল মাল্টি-ভিউ ট্রেনিংয়ে ১৬ জিবিতে আঁটে না, আর ৪B জিরো-শট মডেলও আমাদের টিউন করা ৩B মডেলের মতো ফরম্যাট ধরতে পারেনি।

### Q66. [TRAP] Your Condition C and D took 11.12 seconds per invoice, while Arslan's CPU pipeline took 0.27 seconds. Isn't yours too slow?
- **English:** Arslan's 0.27s system used hard-coded Turkish keywords on fixed e-archive templates and broke whenever layouts changed. Our 11.12s model generalizes across arbitrary unseen layouts without OCR or keyword rules, processes **7,700+ invoices per GPU-day** offline, and is **2.7× faster** than 30-second cloud LLMs. For interactive mobile apps, 4-bit quantization and vLLM serving can cut latency further in future work.
- **বাংলা:** Arslan-এরটা নির্দিষ্ট তুর্কি কিওয়ার্ডের ওপর চলে, লেআউট বদলালেই ফেইল করে। আমাদেরটা যেকোনো নতুন লেআউটে চলে, ক্লাউড LLM-এর চেয়ে প্রায় ৩ গুণ দ্রুত, আর দিনে ৭,৭০০+ বিল প্রসেস করতে পারে।

### Q67. [TRAP] How would a real company actually deploy your system safely?
- **English:** With a smart **Human-in-the-Loop** policy: invoices from known suppliers that pass Phase 3 with clean JSON flow straight into the ERP automatically (>90% automation). Only invoices that trigger a Phase 3 flag, exceed a high-value dollar threshold, or come from a brand-new supplier go to a quick human check—capturing the rare company-name ambiguities cleanly.
- **বাংলা:** চেনা দোকানের ভ্যালিড বিলগুলো সরাসরি অটোমেটিক ERP-তে যাবে (>৯০% অটোমেশন), আর শুধু Phase 3 ফ্ল্যাগড বিল, বড় অঙ্কের বিল, বা একদম নতুন দোকানের বিল দ্রুত মানুষের রিভিউয়ে যাবে।

### Q68. What are the main limitations of your thesis?
- **English:** Four honest limitations:
  1. **4-Field SROIE Schema:** No itemized line-item/tax labels to trigger full accounting sum checks on SROIE.
  2. **Single Corpus & Language:** Tested on English/Malaysian thermal slips—not yet on multi-page corporate PDFs, handwritten bills, or Bengali/Arabic scripts.
  3. **Fixed Macro-ROI Windows & Latency:** Fixed 45%/55% vertical crops suit tall receipts; landscape/multi-page bills need adaptive region detection, and 11.12s is best for batch mode rather than instant mobile capture.
  4. **Unseen Brand-vs.-Legal Naming:** Choosing between storefront logos and registered `SDN BHD` titles remains the main unseen-vendor company error.
- **বাংলা:** ৪টি সৎ সীমাবদ্ধতা: ১) SROIE-তে আইটেম-রো/ট্যাক্স নেই; ২) বাংলা/হাতে লেখা বা মাল্টি-পেজ কর্পোরেট বিলে এখনো টেস্ট হয়নি; ৩) ফিক্সড ৪৫%/৫৫% জুম লম্বা রিসিটের জন্য সেরা (আড়াআড়ি বিলের জন্য অ্যাডাপ্টিভ ক্রপ লাগবে); ৪) অচেনা দোকানে ব্র্যান্ড লোগো বনাম লিগ্যাল নামের দ্বন্দ্ব।

### Q69. What is your Future Work?
- **English:** (1) Evaluate on itemized datasets like **CORD** and multi-page B2B VAT invoices to activate full `Subtotal + Tax = Total` auditing; (2) extend LoRA training to **multilingual & Bengali invoices** for local Bangladeshi SMEs; (3) apply **4-bit quantization + vLLM** and confidence-gated single-view routing to cut latency under 2 seconds; and (4) add lightweight learned layout detection for landscape/multi-page documents.
- **বাংলা:** ১) CORD বা B2B আইটেমাইজড বিলে ফুল ম্যাথ অডিট চালানো; ২) বাংলাদেশের জন্য বাংলা ইনভয়েস সাপোর্ট যোগ করা; ৩) 4-bit quantization ও vLLM দিয়ে ২ সেকেন্ডের নিচে স্পিড আনা; ৪) মাল্টি-পেজ ও আড়াআড়ি বিলের জন্য অ্যাডাপ্টিভ জুম যোগ করা।

### Q70. How did you prevent your Kaggle experiments from losing progress if the session timed out?
- **English:** We built crash-safe atomic checkpointing (saving adapter weights, optimizer state, and step index after each step/epoch) and incremental per-receipt JSON caching during testing, so any interruption resumes smoothly from the exact last step.
- **বাংলা:** প্রতিটি স্টেপ/ইপক শেষে অটোমেটিক চেকপয়েন্ট ও প্রতি রিসিট শেষে ক্যাশ সেভ করার ব্যবস্থা রেখেছিলাম, যাতে Kaggle ডিসকানেক্ট হলেও একদম ওই জায়গা থেকেই আবার চালু হয়।

### Q71. How do you know your results are reproducible and not fabricated?
- **English:** Every run used a fixed random seed (`42`), deterministic greedy decoding, and generated timestamped logs (`reproducibility_manifest.json`, `training_history.json`, and 14 CSV/JSON metric tables). Every single table and chart in our thesis book and conference paper is populated directly from those committed Kaggle output files.
- **বাংলা:** ফিক্সড সিড (`42`), ডিটারমিনিস্টিক ডিকোডিং, এবং Kaggle থেকে আসা টাইমস্ট্যাম্পড JSON/CSV লগ ফাইল থেকে সরাসরি আমাদের থিসিসের প্রতিটি টেবিল ও গ্রাফ তৈরি করা হয়েছে।

### Q72. If you could give one final takeaway sentence to the viva board, what would it be?
- **English:** *"Our thesis proves that a lightweight 0.98%-adapted open-weight 3B Vision-Language Model—paired with guarded image restoration, synchronized multi-view anchoring, and safety-gated deterministic auditing—can deliver accurate, bias-resilient, and 100% offline invoice intelligence on commodity hardware."*
- **বাংলা:** *"আমাদের থিসিস প্রমাণ করে যে মাত্র ০.৯৮% LoRA অ্যাডাপ্টেশন, নিরাপদ প্রি-প্রসেসিং, মাল্টি-ভিউ স্পেশাল অ্যাঙ্করিং এবং সেফটি-গেটেড অডিটের মাধ্যমে একটা সাধারণ লোকাল GPU-তেই ১০০% অফলাইন, নির্ভুল ও কম-বায়াস ইনভয়েস এক্সট্র্যাকশন সিস্টেম তৈরি করা সম্ভব।"*
