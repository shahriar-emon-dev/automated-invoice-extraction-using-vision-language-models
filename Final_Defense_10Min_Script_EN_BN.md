# Final Thesis Defense — 10-Minute Presentation Script & Timing Guide (EN + বাংলা)

- **Title:** Automated Invoice Information Extraction Using Vision Language Models
- **Team (SMUCT CSE):** Emon Hossain (`223071044`) • Md. Nasim Hossain (`223071050`) • Lamia Akter (`223071040`)
- **Total Defense Slot:** `20 Minutes` = **`10:00` Presentation (`12` Core Slides)** + **`10:00` Q&A (`+2` Backup Slides)**
- **PowerPoint Deck:** `SMUCT_Final_Defense_10Min_Presentation.pptx`

## Exact 10-Minute Speaker Schedule (3-Member Split)

| Slide | Time Slot | Duration | Speaker | Official Guideline Coverage |
|---:|---|---:|---|---|
| Slide 1 | `0:00 – 0:25` | `25s` | Speaker 1 (Emon Hossain) | Opening Cover & Team Introduction |
| Slide 2 | `0:25 – 1:20` | `55s` | Speaker 1 (Emon Hossain) | Guideline #1: Final Introduction, Motivation, Problem & Objectives |
| Slide 3 | `1:20 – 2:10` | `50s` | Speaker 1 (Emon Hossain) | Guideline #2: Final Literature Review & Research Gap |
| Slide 4 | `2:10 – 3:10` | `60s` | Speaker 1 (Emon Hossain) | Guideline #3: Complete Finalized Methodology & System Architecture |
| Slide 5 | `3:10 – 4:05` | `55s` | Speaker 2 (Md. Nasim Hossain) | Guideline #3b: Phase 1 Guards & Phase 2 Method 1 Implementation |
| Slide 6 | `4:05 – 4:55` | `50s` | Speaker 2 (Md. Nasim Hossain) | Guideline #3c: Method 2 PEFT LoRA & Method 3 Symbolic Audit |
| Slide 7 | `4:55 – 5:55` | `60s` | Speaker 2 (Md. Nasim Hossain) | Guideline #4 (Experimental Work) + Section 6 (Previous Defense Corrections) |
| Slide 8 | `5:55 – 7:05` | `70s` | Speaker 2 (Md. Nasim Hossain) | Guideline #5a: Final Experimental Results, Curves & Hypothesis Verdicts |
| Slide 9 | `7:05 – 8:00` | `55s` | Speaker 3 (Lamia Akter) | Guideline #5b: Cross-Vendor Bias, Field Breakdown, Phase 3 Audit & Error Taxonomy |
| Slide 10 | `8:00 – 8:45` | `45s` | Speaker 3 (Lamia Akter) | Guideline #6: Fair & Properly Supported Baseline Comparison |
| Slide 11 | `8:45 – 9:25` | `40s` | Speaker 3 (Lamia Akter) | Guideline #7 (Contributions) & #8 (Limitations across 6 dimensions) |
| Slide 12 | `9:25 – 10:00` | `35s` | Speaker 3 (Lamia Akter) | Guideline #9 (Conclusion), #10 (Future Work), Sec 5 (Publication) & Sec 7 (Ready Files) |
| Slide 13 | `Q&A Backup` | `0s` | Any Member (Q&A Only) | Optional Visual Evidence for Q&A (Not part of 10-min talk) |
| Slide 14 | `Q&A Backup` | `0s` | Any Member (Q&A Only) | Optional Visual Evidence for Q&A (Not part of 10-min talk) |

**Verified Core Pacing:** `600 seconds` (`10:00`) | `1293` spoken English words (`~129 words/min` — calm, clear academic delivery).

---

### Slide 1: Title & Team Overview  (`0:00 – 0:25` • Speaker 1 (Emon Hossain))
- **Guideline Item:** Opening Cover & Team Introduction
- **Target Length:** `25 seconds` (`~50 words`)

**EN Speak:** Good morning, respected Chairman, external examiner, and teachers. I am Emon Hossain, with my teammates Md. Nasim Hossain and Lamia Akter from the CSE Department at SMUCT. Today, in ten minutes, we present our final thesis: Automated Invoice Information Extraction Using Vision Language Models. Let us begin with the problem.

**বাংলা গাইড (মনে রাখার টিপস):** খুব শান্ত ও আত্মবিশ্বাসের সাথে গ্রিটিংস দিয়ে আমাদের তিনজনের নাম ও থিসিসের টাইটেল বলুন। ২৫ সেকেন্ডে শেষ করে সরাসরি স্লাইড ২-এ চলে যান।

### Slide 2: Introduction, Problem Statement & Objectives  (`0:25 – 1:20` • Speaker 1 (Emon Hossain))
- **Guideline Item:** Guideline #1: Final Introduction, Motivation, Problem & Objectives
- **Target Length:** `55 seconds` (`~110 words`)

**EN Speak:** Every day, offices still get millions of paper bills and faded receipts. In accounting, even one wrong digit—like reading $8.20 as 58.20—breaks the whole record. Old tools have three big problems. First, normal OCR cannot fix a faded digit once it misreads it. Second, layout models like LayoutLM lose up to 43% accuracy on new unseen shops. Third, cloud LLM APIs take 30 seconds per page and send private bills outside the office. Our main question is: can an offline, three-step Vision-Language system beat base models and cut unseen-shop errors on one 16 GB GPU? To prove it, we tested four clear hypotheses, H1 to H4, and four matching objectives.

**বাংলা গাইড (মনে রাখার টিপস):** সহজ ৩টা সমস্যা বলুন: (১) পুরনো OCR ঝাপসা ডিজিট ভুল পড়লে আর ঠিক করতে পারে না, (২) নতুন দোকানে LayoutLM ৪৩% পর্যন্ত পড়ে যায়, (৩) ক্লাউড LLM স্লো (৩০ সেকেন্ড) ও প্রাইভেসি রিস্ক। এরপর বলুন আমরা ৪টা অবজেক্টিভ ও H1–H4 টেস্ট করেছি।

### Slide 3: Literature Review & Research Gap  (`1:20 – 2:10` • Speaker 1 (Emon Hossain))
- **Guideline Item:** Guideline #2: Final Literature Review & Research Gap
- **Target Length:** `50 seconds` (`~106 words`)

**EN Speak:** We studied five main recent papers and classic SROIE models. Arslan and Wang showed that cropping borders and fixing tilt really help paper bills, but both still depend on old OCR and fixed rules. Krieger showed the biggest weakness: when tested on brand-new shops, LayoutLM dropped 17.4%, and other models dropped up to 43%. Yashwant got 94% with a cloud LLM, but it took 30 seconds per page and still had 5% math errors. Saout also noted that most systems lack proper checking. So the gap is clear: nobody combined safe scan cleaning, zoomed views, light LoRA tuning, and rule checking inside one offline local model.

**বাংলা গাইড (মনে রাখার টিপস):** টেবিলের দিকে ইশারা করে এক-এক লাইনে আগের পেপারগুলোর সীমাবদ্ধতা বলুন: Arslan ও Wang OCR-নির্ভর; Krieger নতুন দোকানে ১৭–৪৩% ড্রপ দেখিয়েছে; Yashwant ক্লাউডে স্লো ও ৫% ম্যাথ ভুল; Saout বলেছে চেকিং নেই। এটাই আমাদের গ্যাপ।

### Slide 4: Complete Methodology: Three-Phase Architecture  (`2:10 – 3:10` • Speaker 1 (Emon Hossain))
- **Guideline Item:** Guideline #3: Complete Finalized Methodology & System Architecture
- **Target Length:** `60 seconds` (`~114 words`)

**EN Speak:** To fill that gap, we built the three-step OCR-free system shown in Figure 1, matching our real code. Step 1 cleans the raw scan on CPU while keeping clean color pixels for the AI. Step 2 removes external OCR completely. It sends three zoomed views of the receipt into our LoRA-tuned Qwen2.5-VL-3B model, which reads the image directly into clean JSON. Step 3 checks the date, total, and missing fields using simple rules. If it finds an error, it zooms in once to re-read safely and formats the date in standard ISO format. Keeping these three steps separate lets us test every part fairly. Now Nasim will explain the details and our test results.

**বাংলা গাইড (মনে রাখার টিপস):** বড় মেথডলজি ডায়াগ্রামটা বাম থেকে ডানে ৩ ধাপে দেখান: Step 1 (ছবি পরিষ্কার), Step 2 (OCR-ছাড়া ৩টা ভিউ + LoRA VLM দিয়ে সরাসরি JSON), Step 3 (রুল চেক + ১ বার জুম রি-চেক + ISO তারিখ)। শেষে সুন্দরভাবে নাসিমকে হ্যান্ডওভার করুন।

### Slide 5: Phase 1 Image Cleaning & Phase 2 Spatial Anchoring  (`3:10 – 4:05` • Speaker 2 (Md. Nasim Hossain))
- **Guideline Item:** Guideline #3b: Phase 1 Guards & Phase 2 Method 1 Implementation
- **Target Length:** `55 seconds` (`~112 words`)

**EN Speak:** Thank you, Emon. Scanned bills often have huge white borders around them, which makes small total numbers blurry. In Step 1, shown on the top left, we safely crop empty white borders while keeping a 2.5% safety margin. Unlike old OCR, we never turn the receipt into harsh black-and-white. Instead, we brighten faded ink softly and fix tilt only when real text lines lean, ignoring slanted rubber stamps. Then, in Method 1 shown on the right, we give the model three views at once: V1 shows the full receipt, V2 zooms into the top 45% for the store name and address, and V3 zooms into the bottom 55% for the grand total.

**বাংলা গাইড (মনে রাখার টিপস):** বাম পাশের ছবি দেখিয়ে বলুন: আগে সাদা ফাঁকা বর্ডার কেটে (২.৫% সেফটি রেখে), হালকা কন্ট্রাস্ট দিয়ে ও নিরাপদ টিল্ট ঠিক করে ছবি রেডি করি (সাদা-কালো না করে)। ডানের সিঙ্গেল রিসিট দেখিয়ে বলুন: তারপর ৩টা ভিউ একসাথে দিই—পুরোটা (V1), উপরের ৪৫% (V2), নিচের ৫৫% (V3)।

### Slide 6: Phase 2 LoRA Adaptation & Phase 3 Verification  (`4:05 – 4:55` • Speaker 2 (Md. Nasim Hossain))
- **Guideline Item:** Guideline #3c: Method 2 PEFT LoRA & Method 3 Symbolic Audit
- **Target Length:** `50 seconds` (`~122 words`)

**EN Speak:** All three views go into Qwen2.5-VL-3B together, which reads tall receipts without squashing them. To train on one free 16 GB Kaggle T4 GPU without memorizing shops, we freeze the vision part and train only 0.98% of the weights using LoRA. We also mask the prompt so training focuses 100% on the JSON output, and we use safe mixed precision so training stays completely stable with zero crashes. In Step 3, simple rules check dates and totals. If a rule flags a bad field, the model zooms in once to fix it safely without breaking good answers. Since SROIE only has four fields and no item rows, we state honestly that full sum checks are ready in code for future itemized bills.

**বাংলা গাইড (মনে রাখার টিপস):** বাম কার্ডে বলুন: Vision অংশ ফ্রিজ রেখে মাত্র ০.৯৮% LoRA ওয়েট ট্রেন করেছি, প্রম্পট মাস্ক করে শুধু JSON-এ ফোকাস করেছি, আর নিরাপদ mixed precision দিয়ে T4 GPU-তে ক্র্যাশ ছাড়া ট্রেন করেছি। ডান কার্ডে বলুন: Step 3 ভুল ধরলে ১ বার জুম রি-চেক করে, আর SROIE-তে আইটেম রো না থাকায় অঙ্ক মেলানোর কোড ভবিষ্যতের জন্য রেডি রাখা হয়েছে।

### Slide 7: Experimental Setup & Previous Defense Refinements  (`4:55 – 5:55` • Speaker 2 (Md. Nasim Hossain))
- **Guideline Item:** Guideline #4 (Experimental Work) + Section 6 (Previous Defense Corrections)
- **Target Length:** `60 seconds` (`~119 words`)

**EN Speak:** We tested on all 973 receipts of the public ICDAR 2019 SROIE v2 dataset. Following feedback from our Proposal and Pre-Defense reviews, we made five key upgrades. First, instead of a random split, we separated shops cleanly, shown on the left: 532 train, 94 validation, 253 seen test bills, and 94 test bills from 79 brand-new unseen shops. Second, we upgraded from small tests to the full 347-receipt run across five stages—1,735 test runs total. Third, we added Ablation B0 and kept base model weights identical using disable-adapter. Fourth, we fixed T4 GPU stability and software version issues. Fifth, we kept our five-receipt Qwen3-VL-4B check separate in the Appendix and proved our results with Bootstrap, McNemar, and Wilcoxon tests.

**বাংলা গাইড (মনে রাখার টিপস):** এটা গাইডলাইনের Section 4 ও Section 6 একসাথে কভার করে! বামের গ্রাফে দেখান ২৫৩ চেনা দোকান + ৯৪ একদম নতুন ৭৯টা দোকান (০ লিকেজ)। আর ডান পাশে আগের প্রি-ডিফেন্সের ফিডব্যাক অনুযায়ী করা ৫টা উন্নতি সহজভাবে বলুন।

### Slide 8: Final Results: Training Curves & Five-Tier Ablation  (`5:55 – 7:05` • Speaker 2 (Md. Nasim Hossain))
- **Guideline Item:** Guideline #5a: Final Experimental Results, Curves & Hypothesis Verdicts
- **Target Length:** `70 seconds` (`~162 words`)

**EN Speak:** Here are our main results. On top, four epochs of LoRA training took 200 minutes on one Kaggle T4. Validation loss hit its lowest point of 0.0365 at Epoch 2 with 98.96% F1, then rose in Epochs 3 and 4 as overfitting started—so early stopping saved Epoch 2. Below, our five-step table shows our biggest finding. Step 1 image cleaning alone—Ablation B0—lifts F1 to 93.66% in just 0.15 seconds. Surprisingly, giving three zoomed views WITHOUT training in Condition B drops F1 to 91.79% and makes total error RMSE jump eleven times to 49.41—rejecting H1, because the untuned model gets confused by overlapping crops. Turning on Epoch 2 LoRA in Condition C flips that completely, jumping F1 to 96.40% and cutting RMSE by 98.5%—proving H2. Full Condition D wins every score: 96.47% F1, 98.02% on seen shops, 92.29% on unseen shops, 0.73 RMSE, 100% valid JSON, and strong H4 proof at p = 0.00019. Now Lamia will share error analysis, comparisons, and conclusions.

**বাংলা গাইড (মনে রাখার টিপস):** এটাই সবচেয়ে পাওয়ারফুল স্লাইড! উপরে দেখান Epoch 2-এ সেরা মডেল (0.0365 val loss) ধরে Early Stopping হয়েছে। নিচে বলুন: Cond B-তে ট্রেনিং ছাড়া ৩টা ছবি দেওয়ায় RMSE ১১ গুণ বেড়ে 49.41 হয়েছিল (H1 Rejected), কিন্তু LoRA দেওয়ার পর (Cond C & D) F1 বেড়ে 96.47% আর RMSE 98.5% কমে 0.73 হয়েছে (H2 ও H4 Supported)! এরপর লামিয়াকে হ্যান্ডওভার করুন।

### Slide 9: Vendor Generalization, Field Metrics & Error Analysis  (`7:05 – 8:00` • Speaker 3 (Lamia Akter))
- **Guideline Item:** Guideline #5b: Cross-Vendor Bias, Field Breakdown, Phase 3 Audit & Error Taxonomy
- **Target Length:** `55 seconds` (`~126 words`)

**EN Speak:** Thank you, Nasim. The left chart shows how well our model handles brand-new shops. Condition D lifts unseen-shop F1 to 92.29%, cuts the unseen-shop gap down to 5.74%, and lowers unseen total RMSE to just 0.121. By field, dates reach 98.56% F1 and totals reach 96.54% F1 with 94.52% exact match. Addresses gain almost 16 points in exact match, while unseen company errors mostly happen when a receipt shows both a big shop logo and a separate legal name. On the right, every real error drops sharply—missing fields hit zero and wrong store names drop 37%. The one tall blue bar is not an error; it is our clean ISO date formatting. Step 3 reached 99.83% safety with zero bad changes and fixed receipt X51006619704 cleanly.

**বাংলা গাইড (মনে রাখার টিপস):** বামের চার্টে দেখান: নতুন অচেনা দোকানেও F1 92.29%, Out RMSE মাত্র 0.121, আর গ্যাপ কমে 5.74%। ডানের চার্টে বলুন: লম্বা নীল বারটা ('Date Superficial Format') কোনো ভুল নয়—ওটা আমাদের ISO তারিখ ফরম্যাটিং; বাকি সব আসল ভুল বড় পরিমাণে কমেছে।

### Slide 10: Fair Comparison with Existing & Baseline Methods  (`8:00 – 8:45` • Speaker 3 (Lamia Akter))
- **Guideline Item:** Guideline #6: Fair & Properly Supported Baseline Comparison
- **Target Length:** `45 seconds` (`~90 words`)

**EN Speak:** To stay completely fair, we separate same-dataset comparisons from different-dataset papers. On the exact same SROIE dataset, our OCR-free Condition D reaches 98.02% on seen shops—beating old OCR models like LayoutLM, PICK, TRIE, and LayoutLMv2, and nearly matching LAMBERT with no OCR engine at all. Compared with Krieger's paper, our 5.74% unseen-shop gap is about three times smaller than their 17% to 43% drop. Compared with 30-second cloud LLMs in Yashwant's paper, our local 3B model runs 2.7 times faster at 11.12 seconds per bill—over 7,700 bills a day—100% offline.

**বাংলা গাইড (মনে রাখার টিপস):** সৎভাবে তুলনা করুন: একই SROIE ডেটাসেটে OCR-ছাড়াই আমাদের 98.02% আগের LayoutLM/PICK/TRIE/LayoutLMv2-কে ছাড়িয়ে গেছে। আর Krieger-এর চেয়ে আমাদের গ্যাপ প্রায় ৩ গুণ কম (5.74% vs 17–43%) এবং ক্লাউড LLM-এর চেয়ে ২.৭ গুণ দ্রুত ও ১০০% অফলাইন।

### Slide 11: Research Contributions & Honest Limitations  (`8:45 – 9:25` • Speaker 3 (Lamia Akter))
- **Guideline Item:** Guideline #7 (Contributions) & #8 (Limitations across 6 dimensions)
- **Target Length:** `40 seconds` (`~95 words`)

**EN Speak:** Our thesis makes four main contributions: first, a clean three-step OCR-free pipeline; second, a stable single-GPU training setup on free Kaggle T4 hardware; third, proving that zoomed crops hurt before LoRA but win big after LoRA; and fourth, a private offline system handling over 7,700 bills per day. We also note six honest limits: SROIE has only four fields with no item rows; fixed crop zones fit vertical slips; we tested one English-Malay dataset; speed is 11 seconds on T4; Bengali and handwritten bills are untested; and unseen brand-versus-legal names still cause some company misses.

**বাংলা গাইড (মনে রাখার টিপস):** বামে ৪টা অবদান (পাইপলাইন, T4 সেটআপ, নতুন আবিষ্কার, অফলাইন স্পিড) সহজভাবে বলুন, আর ডানে সৎভাবে ৬টা লিমিটেশন বলুন।

### Slide 12: Final Conclusion, Future Work & Publication Status  (`9:25 – 10:00` • Speaker 3 (Lamia Akter))
- **Guideline Item:** Guideline #9 (Conclusion), #10 (Future Work), Sec 5 (Publication) & Sec 7 (Ready Files)
- **Target Length:** `35 seconds` (`~87 words`)

**EN Speak:** In conclusion, all four objectives and our main question were fully answered. Safe scan cleaning, three-view LoRA tuning, and rule checking beat base models clearly while cutting unseen-shop errors. For future work, we plan to add itemized B2B bills for live sum checks, smart dynamic cropping, faster 4-bit serving under 3 seconds, and Bengali receipt support. Our thesis book and six-page IEEE paper are ready—Status: Planned for Submission to IEEE ICCIT or IEEE Access—and all files are ready on our laptop. Thank you; we welcome your questions.

**বাংলা গাইড (মনে রাখার টিপস):** শেষ ৩৫ সেকেন্ডে পরিষ্কার কনক্লুশন + ৪টা ফিউচার ওয়ার্ক + Publication Status ('Planned for Submission: IEEE ICCIT / IEEE Access') ও ল্যাপটপে সব ফাইল রেডি আছে জানিয়ে ধন্যবাদ দিয়ে Q&A শুরু করুন!

### Slide 13: [Q&A BACKUP 1] Confusion Matrices & Real Receipt Forensics  (`Q&A Backup` • Any Member (Q&A Only))
- **Guideline Item:** Optional Visual Evidence for Q&A (Not part of 10-min talk)

**EN Speak:** Use this slide only if examiners ask about confusion matrices, Step 3 safety, or real receipt examples like X51006619704 (date fixed), X51005433518 ('$8.20' fixed from '58.20'), or X51005200931 (faded '436.20' read as '438.20' even by Qwen3-VL-4B).

**বাংলা গাইড (মনে রাখার টিপস):** এটি ১০ মিনিটের প্রেজেন্টেশনে দেখাবেন না—শুধু Q&A-তে স্যাররা কনফিউশন ম্যাট্রিক্স বা আসল রিসিটের উদাহরণ চাইলে ক্লিক করে দেখাবেন!

### Slide 14: [Q&A BACKUP 2] Bootstrap 95% CIs & T4 Latency Pareto Frontier  (`Q&A Backup` • Any Member (Q&A Only))
- **Guideline Item:** Optional Visual Evidence for Q&A (Not part of 10-min talk)

**EN Speak:** Use this slide only if examiners ask about confidence intervals, statistical proof, or speed versus accuracy (7.08s → 7.23s → 11.12s = 5.40 bills/min, over 7,700 per GPU-day).

**বাংলা গাইড (মনে রাখার টিপস):** শুধু Q&A-তে স্যাররা Bootstrap CI বা স্পিড/ল্যাটেন্সি নিয়ে প্রশ্ন করলে এই ব্যাকআপ স্লাইডটি দেখাবেন!
