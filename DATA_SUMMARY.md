# Empirical Data Summary (2008–2026)

Pure empirical summary of **all 11 raw datasets** in `data/`—no fabricated outputs or unapproved simulation numbers. For the baseline mathematical framework (equations, assumptions, and study track to build collaboratively), see [MODEL_BASELINE.md](MODEL_BASELINE.md).

---

## 1. Eighteen-Year Overview (2008 vs. 2025/2026)

| Indicator | Earlier Baseline | Latest Reported | Change | Source |
| :--- | :--- | :--- | :--- | :--- |
| **FBI IC3 Complaints** | 275,284 (2008) | 1,008,597 (2025) | **3.66×** | `ic3.gov` |
| **FBI IC3 Reported Losses** | $265.0M (2008) | $20.877B (2025) | **78.8×** | `ic3.gov` |
| **IC3 Mean Loss / Complaint** | ~$963 (2008) | ~$20,702 (2025) | **21.5×** | Derived (`losses / complaints`) |
| **ITRC U.S. Compromises** | 449 (2008) | 3,322 (2025) | **7.40×** | `idtheftcenter.org` |
| **AV-TEST Cumulative Malware** | ~140–150M (2008, approx.) | ~1.38–1.62B+ (2025–2026, scope-dep.) | **~10–11×** | `av-test.org` (450k+/day new) |
| **Microsoft Free AV Protection** | ~75–85% (2010 MSE) | 99.0% / 97.3% (2026) | **+12–24 pp** | `av-test.org` / `av-comparatives.org` |
| **Global Consumer AV Market** | $3.0–3.5B (2015) | $4.7–5.0B (2026) | **~1.4–1.7×** | Analyst ranges |
| **Mandiant Median Dwell Time** | 10 days (2024 report) | 14 days (2026 report) | **+4 days** | Mandiant M-Trends *(author's PC: 55 days)* |
| **IBM Avg. Data Breach Cost** | $4.88M (2024) | $4.44M (2025) | **−9%** | IBM / Ponemon (India ~263 days) |
| **Chainalysis Ransomware** | ~$692M (2020) | ~$820M (2025, −8% YoY) | **Peak $1.1–1.25B (2023)** | Chainalysis 2026 Crypto Crime Report |

---

## 2. How Complaints Changed: 2008 vs. 2024 vs. 2025

File: `data/ic3_complaint_categories_2008_2025.csv`

- **2008 Top Complaint Types (% of 275,284):** Non-delivery **32.9%**, Auction fraud **25.5%**, Credit/debit card fraud **9.0%**, Confidence fraud **7.9%**.
- **2024 Top Volume (859,532 total, $16.6B):** Phishing/spoofing **193,407**, Extortion **86,415**, Personal data breach **64,882** ($1.45B), Non-payment/non-delivery **49,572** ($785M), Investment fraud **47,919** ($6.57B). Loss leaders also included BEC (**$2.77B**) and Tech support (**$1.46B**).
- **2025 Exact Breakdown (1,008,597 total, $20.877B):**
  - **Volume leaders:** Phishing/spoofing **191,561** (**$215.84M** direct loss), Extortion **89,129** (**$122.50M**), Personal data breach **67,456** (**$1.315B**).
  - **Loss leaders:** Investment fraud **$8.65B**, BEC **$3.05B**, Tech support **$2.13B**.
  - **Direct Ransomware:** **$32.32M** reported direct ransom only (excludes downtime, remediation, hardware).
  - **Aggregate Fraud vs. Exploits:** **~85% ($17.7B)** of total losses traced to cyber-enabled fraud/social engineering rather than technical exploits alone!
  - **Special Tags:** Crypto nexus **181,565** (**>$11.3B**); AI-related scams (first year tracked) **22,364** (**~$893M**); Age 60+ **>201k** (**~$7.7B**).

---

## 3. Complete Annual Time Series: FBI IC3 & ITRC (2008–2025)

File: `data/historical_2008_2025_fbi_ic3_itrc.csv`

| Year | IC3 Complaints | IC3 Losses ($M) | ITRC Breaches | Notes |
| :---: | :---: | :---: | :---: | :--- |
| 2008 | 275,284 | 265.0 | 449 | |
| 2009 | 336,655 | 559.7 | 498 | |
| 2010 | 303,809 | — | 662 | IC3 did not publish dollar losses |
| 2011 | 314,246 | 485.3 | 419 | ITRC revisions: 419–421 |
| 2012 | 289,874 | 525.4 | 471 | |
| 2013 | 262,813 | 781.8 | 614 | |
| 2014 | 269,422 | 800.5 | 783 | |
| 2015 | 288,012 | 1,070.0 | 781 | |
| 2016 | 298,728 | 1,330.0 | 1,093 | ITRC revisions: 1,091–1,093 |
| 2017 | 301,580 | 1,410.0 | 1,579 | Equifax era |
| 2018 | 351,937 | 2,710.0 | 1,244 | |
| 2019 | 467,361 | 3,500.0 | 1,473 | |
| 2020 | 791,790 | 4,200.0 | 1,108 | Remote-work surge |
| 2021 | 847,376 | 6,900.0 | 1,862 | |
| 2022 | 800,944 | 10,290.0 | 1,802 | |
| 2023 | 880,418 | 12,500.0 | 3,205 | |
| 2024 | 859,532 | 16,600.0 | 3,158 | +33% losses vs. 2023 |
| 2025 | 1,008,597 | 20,880.0 | 3,322 | First year >1M complaints; 2026 pending early 2027 |

---

## 4. Global Geography & India Context (2020–2026)

Files: `data/global_cybercrime_geography.csv`, `data/india_cybercrime_and_stealer_economics.csv`

- **World Cybercrime Index Top 10 (Bruce et al., *PLOS ONE* 2024):** Russia (58.39), Ukraine (36.44), China (27.86), US (25.01), Nigeria (21.28), Romania (14.83), North Korea (10.61), UK (9.01), Brazil (8.93), India (6.13).
- **Microsoft Digital Defense Report:** US `#1` (~24–25%), UK `#2`, Israel top 3–5, **India `#8` (~2.3%, MDDR 2025) → `#7` (~2.5%, tied Japan, MDDR 2026)**, Ukraine primary target of Russian state-sponsored ops.
- **FBI IC3 International Filings (2025; ~$1.6B foreign losses across 200+ countries):** Canada `#1` (**7,479**), India `#2` (**5,879**)*, Japan `#3` (**5,764**), UK `#4` (**4,106**), Germany (**3,056**). *(\*One blurb labels India #3; raw count 5,879 > 5,764 — verify order in official PDF table.)*
- **India CERT-In Incidents:** 13.91L (2022) → 15.92L (2023) → 20.41L (2024) → **29.44L (2025, +44% YoY)**.
- **India I4C/NCRP Fraud Losses:** ₹2,290–2,350 Cr (2022) → ₹7,463–7,465 Cr (2023) → ₹22,845–22,849 Cr (2024) → ₹19,812–22,495 Cr (2025).
- **India NCRB Formal Registered FIRs (*Crime in India* 2020–2024):**

| Year | 2020 | 2021 | 2022 | 2023 | 2024 |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **Cases** | 50,035 | 52,974 | 65,893 | 86,420 | **101,928** *(7.3/lakh pop; ~69–72% fraud)* |

---

## 5. Piracy Sectors, Breach Mechanics & Infostealer Economics

Files: `data/piracy_motives_and_breach_types.csv`, `data/dwell_time_breach_cost_and_piracy_visits.csv`, `data/threat_and_llm_metrics.csv`

- **MUSO Global Piracy:** `229.4B` (2023) → `216.3B` (2024, −5.72%) → `185.6B` (2025, −14.2%). Top 2024: US `26.68B` (12.33%), India `17.56B` (8.12%), Russia `15.40B` (7.12%), Indonesia `12.11B` (5.60%).
- **Piracy Exposure:** Cracks/keygens = highest risk; pirated games/mods = Kaspersky **`>19M` attempts (Apr 1, 2024 – Mar 31, 2025)**; content-theft sites = DCA/RiskIQ ***Digital Bait* (late 2015)** found **~30–33% (1 in 3 sites)** expose malware (**28×** mainstream).
- **Verizon DBIR:** **2025** = `12,195` breaches, `139` countries (`46%` unmanaged/BYOD vs `30%` enterprise); **2026** = `22,000+` breaches (`31,000+` incidents), `145` countries. Motives: **88–98% financial**, 2–5% espionage, ≤1% fun/grudge/ideology. Malware `63%`, ransomware `44%→48%` (69% refused to pay), vuln exploit `31%`, credentials `~39%`, prior stealer leak **`73%` (1 yr) / `50%` (95 days)**.
- **IBM X-Force Threat Intelligence Index:**
  - **2025:** **`+84%` YoY** infostealer phishing delivery; **`~30%`** valid accounts.
  - **2026:** **`40%` vulnerability exploitation (#1 cause, overtaking phishing)**; **`+44%`** public-facing app exploits; **`>300,000` ChatGPT credentials** exposed by infostealers.
- **Lumma Takedown (May 2025):** `394,000+` Windows PCs in 2 months; `~2,300` C2 domains seized; MaaS pricing `$250–$1,000+/mo` (RedLine `$100–$150/mo`, Vidar `$100–$250+/mo`, logs `$1–$100+`).
- **Chainalysis On-Chain Ransomware:** `~$692M` (2020) → `$765–983M` (2021) → `~$457M` (2022) → **`$1.1–1.25B` (2023, MOVEit/Cl0p peak)** → `~$892M` (2024) → **`~$820M` (2025, −8% YoY; 2026 report)**.

---

## 6. AV-Comparatives 2026 (Full 20-Vendor Roster & Shared Engines!)

File: `data/av_comparatives_2026.csv` (`n = 400` live tests/vendor)

### Key Structural Finding for Modeling: **Shared Engine Families**
Several "separate" consumer AV brands actually share the same core detection engine:
- **Gen Digital family:** Avast, AVG, Norton *(identical `397/400, 5 FP` in Feb–May; identical `400/400` in Jul–Oct!)*
- **Bitdefender family:** Bitdefender, G DATA, Total Defense, VIPRE
- **Avira family:** F-Secure, Fortect, TotalAV

*(Implication: stacking two products from the same family yields near-perfect error correlation $\rho \approx 1$, NOT independent protection!)*

### Feb–May 2026 (All 20 vendors rostered; 7 `ADVANCED+`)
| Vendor | Blocked | Missed | Rate | FP | Award | Engine Family |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| Kaspersky | 399 | 1 | 99.8% | 3 | ADVANCED+ | Kaspersky |
| Bitdefender | 398 | 2 | 99.5% | 5 | ADVANCED+ | Bitdefender |
| Avast / AVG / Norton | 397 | 3 | 99.3% | 5 | ADVANCED+ | Gen Digital |
| **Microsoft Defender** | **396** | **4** | **99.0%** | **0** | **ADVANCED+** | Microsoft |
| TotalAV | 396 | 4 | 99.0% | — | ADVANCED+ | Avira |
| F-Secure | 395 | 5 | 98.8% | — | — | Avira |
| Malwarebytes | 395 | 5 | 98.8% | 39 | STANDARD | Malwarebytes |
| ESET | 394 | 6 | 98.5% | 2 | ADVANCED | ESET |
| K7 / McAfee | 394 | 6 | 98.5% | — | — | K7 / McAfee |
| Trend Micro | 393 | 7 | 98.3% | 83 | TESTED | Trend Micro |
| G DATA | 391 | 9 | 97.8% | — | (FP adj.) | Bitdefender |
| Panda | 386 | 14 | 96.5% | 27 | — | Panda |
| VIPRE | 384 | 16 | 96.0% | 3 | — | Bitdefender |
| Quick Heal | 368 | 32 | 92.0% | 6 | — | Quick Heal |
| Fortect | — | — | — | — | — | Avira |
| Sophos | — | — | — | 4 | — | Sophos |
| Total Defense | — | — | — | — | — | Bitdefender |

### Jul–Oct 2026 (9 `ADVANCED+`: Avast, AVG, Bitdefender, ESET, F-Secure, Kaspersky, McAfee, Norton, Total Defense)
| Vendor | Blocked | Missed | Rate | FP | Award | Engine Family |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| Avast / AVG / Norton | 400 | 0 | 100.0% | — | ADVANCED+ | Gen Digital |
| Bitdefender | 396 | 4 | 99.0% | 1 | ADVANCED+ | Bitdefender |
| **Microsoft Defender** | **389** | **11** | **97.3%** | **28** | **STANDARD** | Microsoft |
| ESET / F-Secure / Kaspersky / McAfee / Total Defense | — | — | — | — | ADVANCED+ | Respective |

*(Note: Defender Jul–Oct `28 FP` confirmed via `microsoft.com` Q&A thread citation; ExpressSupport's `0 FP` claim remains flagged for official PDF check.)*

---

## 7. 2026 Consumer AV Annual Pricing (Economic Model Input $C_{\text{AV}}$)

File: `data/consumer_av_pricing_2026.csv`

| Vendor | US Store / Global MSRP (USD/yr) | India Regional Price (INR/yr) | Approx. India USD/yr |
| :--- | :---: | :---: | :---: |
| Microsoft Defender | $0 | ₹0 | $0 |
| Bitdefender Total Security (1–5 dev) | $22.21–$109.99 | ₹350–₹3,653 + GST | ~$4–$45 |
| Kaspersky Standard/Plus/Premium (1–3 dev) | $39.99–$79.99 | ₹718–₹1,794 | ~$9–$22 |
| Norton 360 Standard/Deluxe (1–3 dev) | $29.99–$59.99 (renewal $99.99+) | ₹899–₹1,199 | ~$11–$15 |
| ESET Home Security (1–3 dev) | $49.99–$179.99 | ₹999–₹5,390 | ~$12–$65 |

---

## 8. LLM Incident Response Reliability (Kramer et al., USENIX SOUPS 2025)
- Evaluated **`N = 18` security analysts** across **`50` real-world security incidents**.
- Standalone LLM mode: **35%** omitted critical details; **42%** injected factual inaccuracies.
- Collaborative human-in-the-loop mode: reduced analyst effort while improving summary readability and consistency.

---

| **AV-Comparatives Jul–Oct 2026:** Kaspersky | **398/400 (99.5%)** | `ADVANCED+` | Exact FP pending PDF |
| **FTC Consumer Sentinel (2024 → 2025)** | $12.5B (med. **$497–$498**) | **$15.8–15.9B** (med. **$414**) | **~50× skew** vs. IC3 mean ($20,702)! |

---

## 10. New Deep-Dive Benchmarks (`data/consumer_loss_and_ai_benchmarks_2026.csv`)

### A. Consumer Loss Skewness (FTC vs. FBI IC3)
- **FTC Consumer Sentinel 2025:** ~3M fraud reports, **`$15.8–$15.9B`** total (imposter `>1M` reports / `$3.5B`; investment `$7.9B`), overall **median loss `$414`** (down from `$497–$498` in 2024; 2024 investment median `>$9,196`).
- **Statistical impact:** IC3's **mean** (`$20,702`) is **~50× larger** than FTC's **median** (`$414`), proving a heavy right tail—Level 5 economic modeling *must* separate median individual losses from extreme BEC/investment outliers!

### B. Peer-Reviewed Piracy Samples & Reporting Bias
- **Iqbal, Aman, Rejendran & Sikdar (2024, *IEEE OJCS*):** **`N = 750` pirated software samples** across 8 Southeast Asian countries (HDDs/DVDs/P2P, 7 AV engines) → **`35%` Trojans**, **`34%` adware**; frequently weakened firewall and UAC settings.
- **Yamagishi, Fujii & Mori (2024, arXiv:2407.16132 — *MalTube / VIPER*):** Cracked software & game-cheat YouTube guides exploit user guilt, suppressing victim reporting (empirically backing the censoring factor $\mathbf{1}_{\text{reported}}$ in Level 0!).

### C. Quantitative AI-for-Malware Benchmarks (Replacing Qualitative Claims)
| System / Paper | Dataset | Recall | F1 / Other | FPR |
| :--- | :--- | :---: | :---: | :---: |
| Behavioral rules alone (*Trident* Table 1) | BODMAS | 0.942 | F1 = 0.964 | **0.0160** |
| Behavioral rules + LLM (*Trident* Table 1) | BODMAS | 0.936 | F1 = 0.966 | 0.0024 |
| Static GBDT (*Trident* Table 1) | BODMAS | 0.936 | F1 = 0.966 | 0.0010 |
| GBDT w/ monthly updates (*Trident* Table 1) | BODMAS | 0.958 | F1 = 0.978 | 0.0008 |
| **Trident (LLM + Behavioral, arXiv:2605.00297)** | BODMAS | **0.964** | **F1 = 0.982** | **0.0003** *(53× lower!)* |
| **CHASE (arXiv:2601.06838)** | 3,000 PyPI pkgs (500 mal / 2,500 ben) | **0.984** | Median 4.5 min/pkg | **0.0008** |
| **MaLAware Qwen2.5-7B (arXiv:2504.01145)** | 133 malware samples | ROUGE-1 0.3876 | BERTScore F1 0.6359 | Prec 0.6305 |
| **MaLAware Mistral-7B (arXiv:2504.01145)** | 133 malware samples | ROUGE-2 0.0952 | ROUGE-L 0.1995 | Distinct-2 0.7697 |

### D. Post-Lumma Cookie Theft, App-Bound Encryption & MFA Limits
- **Chrome App-Bound Encryption (ABE) arms race (2024–2026):** Introduced in Chrome 127 (`v20_master_key`), bypassed by LummaC2, StealC, Vidar, Meduza, Rhadamanthys, and 2026 strains (e.g., *VoidStealer*) via headless `--remote-debugging-port`, path canonicalization (**`CVE-2025-34092`**), and hardware-breakpoint debugger memory scraping.
- **ClickFix (2025–2026):** Fake CAPTCHA / error popups trick users into pasting PowerShell commands directly into Windows Run/Terminal, bypassing browser download checks.
- **Legacy MFA vs. FIDO2 / Passkeys:** Microsoft/Google report legacy MFA blocks `>99.9%` of *automated bulk password attacks*, **not** stolen session cookies or real-time AiTM proxies—origin-bound **FIDO2 / passkeys** close the AiTM gap, while local infostealer token replay requires endpoint integrity.

### E. AV-TEST Updated Year-by-Year Landmarks
- `2013: ~172M` → `2014: 243–265M` → `2015: 452–500M` (`143.9M` new) → `2018: 105M+` new → `2019: 114.3M` new → `2021: crossed 1B` (`~150M` new) → `2023: 100M+` new (`~1.2–1.3B`) → `2025: ~1.4–1.56B` (Windows ~1B) → **`2026 live: 1.62–1.63B+`** (`450k–560k/day`).

---

## 9. Remaining Open Verification Gaps
See [TASKS.md](TASKS.md) (and GitHub Issues) for the full trackable list of remaining primary-PDF extractions, local PC unknowns, and collaborative mathematical-modeling milestones.
