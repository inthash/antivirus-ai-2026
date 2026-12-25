# Project Task Board (`antivirus-ai-2026`)

Mirrored as **GitHub Issues** on `inthash/antivirus-ai-2026` so every task is tracked in one place.

---

## Track A — Empirical Data & Primary-PDF Verification
- [x] Unbroken 18-year FBI IC3 & ITRC time series (2008–2025)
- [x] IC3 complaint category shift (2008 vs. 2024 vs. 2025, incl. 85% fraud / $17.7B & exact Phishing/Extortion/Breach/Ransomware numbers)
- [x] Global cybercrime geography (WCI top 10, MDDR 2025/2026 India #8→#7, IC3 foreign #1–#4)
- [x] India CERT-In, I4C/NCRP (2022–2025) & exact NCRB *Crime in India* series (2020–2024)
- [x] 2026 Consumer AV pricing dataset (USD MSRP/promo & India INR)
- [x] AV-Comparatives 20-vendor rosters & shared-engine family mapping
- [x] Verify Kramer et al. (SOUPS 2025) sample size (`N=18`, `50` incidents), IBM X-Force 2025/2026, Chainalysis 2026, DCA *Digital Bait* (2015), Kaspersky gaming window (Apr 2024–Mar 2025)
- [ ] **Open:** Download & extract remaining cells from official **AV-Comparatives Feb–May 2026 PDF** (Fortect/Sophos/Total Defense blocked counts + missing FP/award cells)
- [ ] **Open:** Download & extract remaining 15 vendor scores from official **AV-Comparatives Jul–Oct 2026 PDF** (and double-check Defender `28 FP` vs ExpressSupport `0 FP`)
- [ ] **Open:** Record exact dated December cumulative malware snapshots from **AV-TEST / AV-ATLAS** (2008–2025; reconcile core vs. PUA scope)
- [ ] **Open:** Verify **India vs. Japan** rank order (`5,879` vs `5,764`) in the official **FBI IC3 2025 PDF** Top 20 Foreign Countries table
- [ ] **Open:** Check primary PDFs for **Kaspersky annual bulletin** (`500k/day`, `+59%` stealers), **Microsoft MDDR** (`4.7M/day` exact edition), and **Verizon DBIR 2025/2026** footnotes (`73%`, `50%` within 95 days)
- [ ] **Open:** Add full-year **2026 FBI IC3** & **ITRC** reports upon release (early 2027)

## Track B — Local Case Study ($N = 1$, Oct 29 – Dec 24, 2026)
- [ ] **Open:** Inspect elevated/admin-only **Microsoft Defender exclusions** (`Get-MpPreference` as Admin)
- [ ] **Open:** Verify `109.94.209.70` `hosts` entries (confirm whether legitimate FitGirl clone-blocker or malicious hijack)
- [ ] **Open:** Review whether to remove `D:\Games\utweb_installer.exe` and `btweb` startup entry (plus OS wipe / clean-install decision using Level 6!)
- [ ] **Open:** Document MFA/token rotation status for Gmail, Spotify, and Steam

## Track C — Mathematical Model Baseline & Collaborative Python Build
- [x] Draft formal baseline blueprint & learning plan (`MODEL_BASELINE.md`) with zero fabricated parameters
- [ ] **Open:** Level 1 — Write `src/level1_av_stats.py` together (Wilson + Clopper–Pearson CIs, Fisher vs. McNemar bounds, sample-size power theorem)
- [ ] **Open:** Level 2 — Write `src/level2_bayes_risk.py` together (Axelsson PPV curve + residual-risk floor after $k$ clean checks)
- [ ] **Open:** Level 3 — Write `src/level3_dependence.py` together (correlated failure $\rho$, Fréchet–Hoeffding bounds, shared-engine clustering)
- [ ] **Open:** Level 4 — Write `src/level4_exfil_race.py` together (competing-risks Exp & Weibull race; 55-day vs. 14-day vs. 95-day calibration)
- [ ] **Open:** Level 5 — Prove Gordon–Loeb $1/e$ theorem & write `src/level5_economics.py` (India INR vs. US USD break-even loss $L^*$)
- [ ] **Open:** Level 6 — Write `src/level6_optimal_stop.py` together (Markov chain + POMDP belief threshold / value iteration for clean vs. wipe)
- [ ] **Open (Stretch):** Level 7 — Explore Stackelberg/QIF formulation (inspired by Malacaria et al., Dec 2026, arXiv:2612.30606)

## Track D — LaTeX Paper & Publication Polish
- [x] Update `paper/main.tex` to `v0.6` with verified empirical data + formal baseline math framework (no premature results)
- [ ] **Open:** Check `paper/main.tex` prose, tables, and personal bias statement line by line with the author
- [ ] **Open:** Insert collaboratively generated figures/tables from Track C as each Level is completed
- [ ] **Open:** Decide whether to sanitize personal incident details before making the repo or PDF public (arXiv/Zenodo/`Weird_ahh-Projects-`)
