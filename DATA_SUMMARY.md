# Comparative Statistical Data Summary (2008–2026)

This document summarizes **all raw empirical data currently collected** in `data/`. No predictive models or unapproved assumptions are included here—only verified reported figures, ranges, and basic ratios computed directly from those numbers.

---

## 1. Headline 18-Year Comparative Shifts (2008 vs. 2025/2026)

| Indicator | Baseline (Earlier Year) | Latest Reported Value | Simple Change | Primary Source |
| :--- | :--- | :--- | :--- | :--- |
| **FBI IC3 Annual Complaints** | 275,284 (2008) | 1,008,597 (2025) | **3.66×** (+266%) | `ic3.gov` / `fbi.gov` |
| **FBI IC3 Reported Losses** | $265.0M (2008) | $20.88B (2025) | **78.8×** (+7,779%) | `ic3.gov` / `fbi.gov` |
| **FBI IC3 Mean Loss / Complaint** | ~$963 (2008) | ~$20,702 (2025) | **21.5×** | Derived (`losses / complaints`) |
| **ITRC U.S. Data Compromises** | 449 (2008) | 3,322 (2025) | **7.40×** (+640%) | `idtheftcenter.org` |
| **AV-TEST Cumulative Malware** | ~140–150M (2008, approx.) | ~1.5–1.62B+ (2025, approx.) | **~10–11×** | `av-test.org` (verify exact snapshot) |
| **Microsoft Free AV Protection** | ~75–85% (2010 MSE) | 99.0% / 97.3% (2026) | **+12 to +24 pp** | `av-test.org` / `av-comparatives.org` |
| **Global Consumer AV Market** | $3.0–3.5B (2015) | $4.7–5.0B (2026) | **~1.4–1.7×** | Analyst ranges (Gartner/Statista/IDC) |

> **Key Empirical Paradox:** Between 2008 and 2025, Microsoft's free built-in antivirus rose from a weak baseline (losing AV-TEST certification in mid-2013) to 97.3–99.0% in 2026 lab tests—yet reported U.S. cybercrime losses climbed **78.8×** and breaches rose **7.4×**. Meanwhile, the standalone consumer AV market grew slowly (~1.5× since 2015).

---

## 2. Complete Annual Time Series: FBI IC3 & ITRC (2008–2025)

File: `data/historical_2008_2025_fbi_ic3_itrc.csv`

| Year | IC3 Complaints | IC3 Losses ($M) | IC3 Loss / Complaint ($) | ITRC U.S. Compromises | Notes |
| :---: | :---: | :---: | :---: | :---: | :--- |
| **2008** | 275,284 | 265.0 | $963 | 449 | |
| **2009** | 336,655 | 559.7 | $1,663 | 498 | |
| **2010** | 303,809 | — | — | 662 | IC3 did not publish dollar losses in 2010 |
| **2011** | 314,246 | 485.3 | $1,544 | 419 | ITRC revisions: 419–421 |
| **2012** | 289,874 | 525.4 | $1,813 | 471 | |
| **2013** | 262,813 | 781.8 | $2,975 | 614 | |
| **2014** | 269,422 | 800.5 | $2,971 | 783 | |
| **2015** | 288,012 | 1,070.0 | $3,715 | 781 | |
| **2016** | 298,728 | 1,330.0 | $4,452 | 1,093 | ITRC revisions: 1,091–1,093 |
| **2017** | 301,580 | 1,410.0 | $4,675 | 1,579 | Equifax era |
| **2018** | 351,937 | 2,710.0 | $7,700 | 1,244 | |
| **2019** | 467,361 | 3,500.0 | $7,489 | 1,473 | |
| **2020** | 791,790 | 4,200.0 | $5,304 | 1,108 | Remote-work surge |
| **2021** | 847,376 | 6,900.0 | $8,143 | 1,862 | |
| **2022** | 800,944 | 10,290.0 | $12,847 | 1,802 | |
| **2023** | 880,418 | 12,500.0 | $14,198 | 3,205 | |
| **2024** | 859,532 | 16,600.0 | $19,313 | 3,158 | +33% losses vs. 2023 |
| **2025** | 1,008,597 | 20,880.0 | $20,702 | 3,322 | First year >1M complaints; 2026 pending early 2027 |

---

## 3. AV-Comparatives 2026 Comparison ($n = 400$ Live Tests per Vendor)

File: `data/av_comparatives_2026.csv` *(partial: 9 of 20 Feb–May vendors + Defender Jul–Oct)*

| Vendor / Product | Cycle | Blocked | Missed | Rate | False Alarms | Award |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| Kaspersky Premium | Feb–May 2026 | 399 | 1 | 99.8% | 3 | ADVANCED+ |
| Bitdefender Total Security | Feb–May 2026 | 398 | 2 | 99.5% | 5 | ADVANCED+ |
| Avast One / Free AV | Feb–May 2026 | 397 | 3 | 99.3% | 5 | ADVANCED+ |
| AVG AntiVirus Free | Feb–May 2026 | 397 | 3 | 99.3% | 5 | ADVANCED+ |
| Norton AntiVirus Plus / 360 | Feb–May 2026 | 397 | 3 | 99.3% | 5 | ADVANCED+ |
| **Microsoft Defender** | **Feb–May 2026** | **396** | **4** | **99.0%** | **0** | **ADVANCED+** |
| Malwarebytes Premium | Feb–May 2026 | 395 | 5 | 98.8% | 39 | STANDARD |
| ESET HOME Security | Feb–May 2026 | 394 | 6 | 98.5% | 2 | ADVANCED |
| Trend Micro Internet Security | Feb–May 2026 | 393 | 7 | 98.3% | 83 | TESTED |
| **Microsoft Defender** | **Jul–Oct 2026** | **389** | **11** | **97.3%** | **28** | **STANDARD** |

---

## 4. Chainalysis On-Chain Ransomware Payouts (2020–2025)

| Year | Payouts ($M USD) | Note |
| :---: | :---: | :--- |
| 2020 | ~692 | Revised upward as wallets labeled |
| 2021 | 765–983 | Range across report revisions |
| 2022 | ~457 | Dip amid takedowns & victim refusals |
| 2023 | 1,100–1,250 | Peak year (MOVEit era) |
| 2024 | ~892 | Verify latest revision |
| 2025 | 820–900 | Flat payouts despite high claimed volume |

---

## 5. Threat Vectors, Piracy, AI/LLM Reliability & Dataset Scale

File: `data/threat_and_llm_metrics.csv`

- **Piracy / Gaming & Daily Volume:** Kaspersky (>19M game/crack/mod lure attacks/yr; ~500k new malicious files/day; +59% YoY password stealers; +51% YoY spyware); Microsoft Digital Defense (~4.7M new malware blocks/day).
- **Identity / Infostealers:** IBM X-Force (+84% YoY infostealer phishing delivery; ~33% valid-account attacks); Verizon DBIR (73% of ransomware victims had prior infostealer/cred leak in 1 yr, 50% within 95 days; 46% unmanaged/BYOD vs. 30% enterprise); FBI IC3 2024 (193,407 phishing/spoofing complaints) and 2025 (22,364 AI-related complaints, ~$893M).
- **AI / LLM Incident Response:** Kramer et al. (USENIX SOUPS 2025) reported **35%** critical omissions and **42%** factual inaccuracies in LLM IR summaries.
- **Public Technical Benchmarks:** EMBER2024 (3,238,315 files; 6,315 evasive AV-bypass challenge set), BODMAS (134,435 files, 581 families), SOREL-20M (~20M PE files), LOLBAS (245 Windows LOLBin entries).
- **Local Single-Host Case Study ($N=1$, Oct 29 – Dec 24, 2026):** 55-day staging-to-triage gap; 2 malicious scheduled tasks removed; 4 loader folders removed; 17.2–19.4 MB opaque `Resources.resx` blobs; 3 compromised accounts reported (Gmail, Spotify, Steam).

---

## 6. Pending Verification Gaps
1. Complete remaining 11 AV-Comparatives Feb–May 2026 vendors and Jul–Oct 2026 vendors from official PDFs.
2. Replace approximate AV-TEST yearly milestones with exact December snapshot counts from `av-test.org`.
3. Confirm exact edition years and sample sizes (`N`) for Verizon DBIR, IBM X-Force, Kaspersky, and Microsoft Digital Defense Report PDFs.
4. Add 2026 full-year FBI IC3 and ITRC totals when released in early 2027.
