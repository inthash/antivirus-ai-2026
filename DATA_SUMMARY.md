# Empirical Data Summary (2008–2026)

Pure empirical summary of **all raw datasets** in `data/`—no predictive modeling or unapproved assumptions yet.

---

## 1. Eighteen-Year Overview (2008 vs. 2025/2026)

| Indicator | Earlier Baseline | Latest Reported | Change | Source |
| :--- | :--- | :--- | :--- | :--- |
| **FBI IC3 Complaints** | 275,284 (2008) | 1,008,597 (2025) | **3.66×** | `ic3.gov` |
| **FBI IC3 Reported Losses** | $265.0M (2008) | $20.88B (2025) | **78.8×** | `ic3.gov` |
| **IC3 Mean Loss / Complaint** | ~$963 (2008) | ~$20,702 (2025) | **21.5×** | Derived (`losses / complaints`) |
| **ITRC U.S. Compromises** | 449 (2008) | 3,322 (2025) | **7.40×** | `idtheftcenter.org` |
| **AV-TEST Cumulative Malware** | ~140–150M (2008, approx.) | ~1.5–1.62B+ (2025, approx.) | **~10–11×** | `av-test.org` (verify exact snapshot) |
| **Microsoft Free AV Protection** | ~75–85% (2010 MSE) | 99.0% / 97.3% (2026) | **+12–24 pp** | `av-test.org` / `av-comparatives.org` |
| **Global Consumer AV Market** | $3.0–3.5B (2015) | $4.7–5.0B (2026) | **~1.4–1.7×** | Analyst ranges |
| **Mandiant Median Dwell Time** | 10 days (2024 report) | 14 days (2026 report) | **+4 days** | Mandiant M-Trends *(author's PC: 55 days)* |
| **IBM Avg. Data Breach Cost** | $4.88M (2024) | $4.44M (2025) | **−9%** | IBM / Ponemon (lifecycle ~254–263 days) |

---

## 2. How Complaints Changed: 2008 vs. 2024 vs. 2025

File: `data/ic3_complaint_categories_2008_2025.csv`

- **2008 Top Complaint Types (% of 275,284 complaints):** Non-delivery **32.9%**, Auction fraud **25.5%**, Credit/debit card fraud **9.0%**, Confidence fraud **7.9%**.
- **2024 Top Volume (859,532 total, $16.6B):** Phishing/spoofing **193,407**, Extortion **86,415**, Personal data breach **64,882** ($1.45B), Non-payment/non-delivery **49,572** ($785M), Investment fraud **47,919** ($6.57B). Top dollar losses also included BEC (**$2.77B**) and Tech support (**$1.46B**).
- **2025 Highlights (1,008,597 total, ~$20.88B):** Investment fraud **$8.65B**, BEC **$3.05B**, Tech support **$2.13B**; **Crypto nexus:** 181,565 complaints (**>$11.3B**); **AI-related scams (first year tracked):** 22,364 complaints (**~$893M**); **Age 60+:** >201k complaints (**~$7.7B**, up from ~$4.8B in 2024).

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

## 4. Global Geography: Where Attacks Originate & Where They Hit

File: `data/global_cybercrime_geography.csv`

### Top 10 Cybercrime-Producing Countries — World Cybercrime Index (Bruce et al., *PLOS ONE* 2024)
| Rank | Country | Impact | Professionalism | Tech Skill | WCI Score | Specialization |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | Russia | 8.96 | 8.81 | 8.73 | **58.39** | Malware / targeted attacks |
| 2 | Ukraine | 8.37 | 8.29 | 8.24 | **36.44** | Malware / targeted attacks |
| 3 | China | 8.22 | 7.70 | 7.81 | **27.86** | Core six hub |
| 4 | United States | 7.99 | 7.21 | 7.21 | **25.01** | Balanced hub |
| 5 | Nigeria | 8.25 | 6.49 | 5.80 | **21.28** | Scams / advance-fee fraud |
| 6 | Romania | 7.12 | 7.04 | 7.15 | **14.83** | Balanced hub |
| 7 | North Korea | 7.91 | 7.23 | 7.38 | **10.61** | Crypto theft / state finance |
| 8 | United Kingdom | 7.86 | 7.21 | 6.75 | **9.01** | Top 10 hub |
| 9 | Brazil | 6.90 | 6.35 | 6.32 | **8.93** | Top 10 hub |
| 10 | India | 7.90 | 6.60 | 6.65 | **6.13** | Balanced; mid-tech scams |

### Most Targeted / Complainant Countries
- **Microsoft Digital Defense Report (2024–2025):** **United States #1** (~24–25% of global customer impact), **United Kingdom #2**, **Israel** (top 3–5; central target of Iranian ops), **India** (rank ~7–8), **Ukraine** (primary focus of Russian state-sponsored ops).
- **FBI IC3 International Filings (2025):** **Canada #1** (7,479), **India #2** (5,879), **United Kingdom #4** (4,106), **Germany** (3,056); ~$1.6B total foreign losses across 200+ countries.

---

## 5. Piracy Sectors & Malware Exposure Risk

Files: `data/piracy_motives_and_breach_types.csv`, `data/dwell_time_breach_cost_and_piracy_visits.csv`

- **Global Piracy Demand (MUSO):** **229.4B** visits (2023) → **216.3B** (2024, −5.72%) → **185.6B** (2025, −14.2%).
- **Software cracks / keygens / patchers:** **Highest risk** (requires running privileged native executables; routinely bundled with infostealers, miners, backdoors).
- **Pirated games / mods / cheats:** **Very high risk** (Kaspersky tracked **>19M attempted attacks/yr** disguised around popular titles targeting Steam/Epic/Discord credentials & droppers).
- **Pirated movies / TV / streaming sites:** **Moderate–high risk** (Digital Citizens Alliance / RiskIQ found **~33%, 1 in 3 sites**, expose visitors to malware via malicious ads, fake codecs, and drive-by downloads).

---

## 6. Why Attackers Hack & Types of Malware Breaches

- **Motives (Verizon DBIR 2024–2026):** **Financial gain: 88–98%** of breaches (~95%+ in 2024, ~88% in 2025); **Espionage: 2–5%** overall (up to 17–18% in public administration / select verticals); **Fun, Grudge, Ideology: ≤1% each** (grudge 1–3% in insider subsets).
- **Breach Mechanics (Verizon DBIR 2025–2026):**
  - Malware appeared in **63%** of confirmed breaches (2026 DBIR; 22,000+ breaches, 145 countries).
  - Ransomware appeared in **44%** (2025; 88% of SMB breaches) → **48%** (2026; 69% of victims refused to pay).
  - **2026 Shift:** Vulnerability exploitation (**31%**) overtook credential abuse as the #1 initial access vector for the first time, yet credential compromise remained present in **~39%** of all breaches.
  - **Infostealer-to-Ransomware Pipeline:** **73%** of ransomware victims had a prior infostealer/credential leak within 1 year (**50%** within 95 days); **46%** of compromised corp-login systems were unmanaged/personal devices vs. **30%** enterprise.
- **Chainalysis Ransomware On-Chain Payouts (2020–2025):** Peak in **2023 ($1.1–1.25B)** driven by Cl0p's **MOVEit Transfer** extortion-only campaign (>$100M alone); fell in **2024 (~$814–892M)** and **2025 ($820–900M)** after LockBit/ALPHV disruptions and higher victim refusal rates.

---

## 7. AV-Comparatives 2026 & AI Triage Context

File: `data/av_comparatives_2026.csv` (`n = 400` tests per vendor; 9 of 20 Feb–May vendors collected)
- **Kaspersky Premium:** 99.8% (399/400, 3 FP, `ADVANCED+`) — highest raw protection so far.
- **Bitdefender Total Security:** 99.5% (398/400, 5 FP, `ADVANCED+`).
- **Avast / AVG / Norton:** 99.3% (397/400, 5 FP, `ADVANCED+`).
- **Microsoft Defender (Feb–May 2026):** 99.0% (396/400, **0 FP**, `ADVANCED+`) → **Jul–Oct 2026:** 97.3% (389/400, 28 FP, `STANDARD`).
- **Malwarebytes:** 98.8% (39 FP); **ESET:** 98.5% (2 FP); **Trend Micro:** 98.3% (83 FP).
- **LLM IR Reliability (Kramer et al., USENIX SOUPS 2025):** **35%** critical omissions, **42%** factual inaccuracies.

---

## 8. Pending Verification Gaps
1. Remaining 11 AV-Comparatives Feb–May 2026 vendors & full Jul–Oct 2026 table from official PDFs.
2. Exact AV-TEST yearly December malware snapshots (2008–2025) from `av-test.org`.
3. Primary PDF checks for exact edition years / sample sizes: Verizon DBIR, IBM X-Force, Kaspersky gaming report, Microsoft MDDR, Digital Citizens Alliance, ReasonLabs.
4. Full 2026 FBI IC3 & ITRC reports (expected early 2027) and NDSS 2026 *Agent-Lock* author list.

---

## 9. Expanded Findings: Full AV Table, India Data, Infostealer Economics & Top Piracy Countries

Added in `data/av_comparatives_2026.csv` (now **17 of 20** Feb–May 2026 vendors) and `data/india_cybercrime_and_stealer_economics.csv`:

### A. AV-Comparatives Feb–May 2026 (`n = 400`, 17 vendors recorded; verify missing FP/awards from PDF)
| Vendor / Product | Blocked | Missed | Rate | FP | Award |
| :--- | :---: | :---: | :---: | :---: | :--- |
| Kaspersky Premium | 399 | 1 | 99.8% | 3 | ADVANCED+ |
| Bitdefender Total Security | 398 | 2 | 99.5% | 5 | ADVANCED+ |
| Avast / AVG / Norton | 397 | 3 | 99.3% | 5 | ADVANCED+ |
| Microsoft Defender / TotalAV* | 396 | 4 | 99.0% | 0 / — | ADVANCED+ / — |
| F-Secure* / Malwarebytes | 395 | 5 | 98.8% | — / 39 | — / STANDARD |
| ESET / K7* / McAfee* | 394 | 6 | 98.5% | 2 / — / — | ADVANCED / — / — |
| Trend Micro | 393 | 7 | 98.3% | 83 | TESTED |
| G DATA Total Security* | 391 | 9 | 97.8% | — | (adjusted for FP) |
| Panda Free Antivirus* | 386 | 14 | 96.5% | — | — |
| VIPRE Advanced Security* | 384 | 16 | 96.0% | — | — |
| Quick Heal Total Security* | 368 | 32 | 92.0% | — | — |

*\*False-positive counts and award tiers pending verification against the official AV-Comparatives PDF.*

### B. India Cybercrime & Technical Incidents (2022–2025)
| Year | CERT-In Incidents | I4C/NCRP Financial Fraud Losses | Notes |
| :---: | :---: | :---: | :--- |
| 2022 | ~13.91 lakh (1.39M) | ~₹2,290–2,350 Cr | |
| 2023 | ~15.92 lakh (1.59M) | ~₹7,463–7,465 Cr | |
| 2024 | ~20.41 lakh (2.04M) | ~₹22,845–22,849 Cr | +200%+ YoY loss surge |
| 2025 | ~29.44 lakh (2.94M) | ~₹19,812–22,495 Cr | CERT-In +44% YoY (>2× 2022); NCRB formal FIRs rose from ~52k to 86k+/yr |

### C. Infostealer Economics & May 2025 Lumma Takedown
- **Lumma Stealer takedown (May 2025 — Microsoft DCU, DOJ/FBI, Europol, JC3):** **394,000+ Windows PCs** infected in just two months (Mar 16 – May 16, 2025); **~2,300 C2 domains** seized/sinkholed.
- **Dark-web MaaS pricing:** Lumma **$250–$1,000+/mo** (source ~$20k), RedLine **$100–$150/mo** (Operation Magnus), Vidar **$100–$250+/mo**; individual **stealer logs** sell for **$1–$100+** each.

### D. MUSO Top Piracy Countries (2024; 216.3B total visits)
| Rank | Country | Visits (Billions) | Global Share |
| :---: | :--- | :---: | :---: |
| 1 | United States | ~26.68B | ~12.33% |
| 2 | India | ~17.56B | ~8.12% |
| 3 | Russia | ~15.40B | ~7.12% |
| 4 | Indonesia | ~12.11B | ~5.60% |

### E. Verified Author Correction
- **NDSS WOSOC 2026 *Agent-Lock*:** Author **Samuel Addington** (California State University Long Beach / UIUC).

---

## 10. Additional Jul–Oct 2026 AV-Comparatives Rows & Source Conflict Flag

Added to `data/av_comparatives_2026.csv` (archive for Feb–May 2026: `https://www.av-comparatives.org/tests/real-world-protection-test-february-may-2026/`):

| Vendor / Product (Jul–Oct 2026, `n = 400`) | Blocked | Missed | Rate | FP | Award |
| :--- | :---: | :---: | :---: | :---: | :--- |
| Avast Free Antivirus | 400 | 0 | 100.0% | — | ADVANCED+ |
| AVG AntiVirus Free | 400 | 0 | 100.0% | — | ADVANCED+ |
| Bitdefender Total Security | 396 | 4 | 99.0% | 1 | ADVANCED+ |
| Microsoft Defender Antivirus | 389 | 11 | 97.3% | **28*** | STANDARD |

*\*Source conflict noted: one Microsoft community/Q&A summary reports **28 false positives**, while another summary (`expresssupport.com`) reports **0 false positives** for Defender in Jul–Oct 2026. Must verify directly against the official AV-Comparatives Jul–Oct 2026 PDF.*

### Additional AV-TEST Annual New-Sample Precision
- **2015:** ~143.9M new malware/PUA samples
- **2016:** ~115.1M new malware/PUA samples
- **2019:** ~114.3M new malware/PUA samples
