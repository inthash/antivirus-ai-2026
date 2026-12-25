# Complete Sources & Verification Registry

This file lists **every paper, benchmark, dataset, government/industry report, pricing source, and local log** used in `antivirus-ai-2026` (`av_relevance_2026`), along with canonical URLs/DOIs and honest verification status. No figure should be treated as final without checking the primary PDF directly where flagged.

---

## 1. Foundational Academic Papers (Theory, Evaluation & Multi-AV Statistics)

| Short Name | Authors (Year) | Title & Venue | Canonical URL / DOI | Verification Status |
| :--- | :--- | :--- | :--- | :--- |
| **Bruce et al. (2024)** | M. Bruce, J. Lusthaus, R. Kashyap, N. Phair, F. Varese (Apr 2024) | *Mapping the Global Geography of Cybercrime with the World Cybercrime Index*, *PLOS ONE* 19(4):e0297312 | https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0297312 | Top-10 WCI table verified |
| **Botacin et al. (2020)** | M. Botacin, F. Ceschin, P. de Geus, A. Grégio (2020) | *We Need to Talk About AntiViruses: Challenges & Pitfalls of AV Evaluations*, *Computers & Security* 95:101859 | https://doi.org/10.1016/j.cose.2020.101859 | Citation, DOI, pitfalls verified |
| **Zhu et al. (2020)** | S. Zhu, J. Shi, L. Yang, B. Qin, Z. Zhang, L. Song, G. Wang (2020) | *Measuring and Modeling the Label Dynamics of Online Anti-Malware Engines*, *29th USENIX Security Symposium* | https://www.usenix.org/ | Authors, venue, year verified; key result: correlated AV engines & aggregation threshold bias |
| **Marchetto (2026)** | A. Marchetto (Aug 2026) | *On the Antivirus Detection Delay and Malware Defense Evasion Techniques: A VirusTotal-Based Evaluation*, *Journal of Computer Virology and Hacking Techniques* 22(1):83 | Springer / `unitn.it` | Author, journal, vol/issue/page, Cochran's Q + **McNemar's test** verified |
| **Malacaria et al. (2026)** | P. Malacaria, Y. Zhang, S. D. Ho (Dec 18, 2026) | *Information-Enhanced Stackelberg Security Games: A Quantitative Information Flow Approach*, arXiv | https://arxiv.org/abs/2612.30606 | arXiv ID, authors, date, abstract verified |
| **Gordon & Loeb (2002)** | L. A. Gordon, M. P. Loeb (2002) | *The Economics of Information Security Investment*, *ACM TISSEC* 5(4):438–457 | https://doi.org/10.1145/581271.581274 | Citation, DOI, $1/e$ theorem verified |
| **Axelsson (2000)** | S. Axelsson (2000) | *The Base-Rate Fallacy and the Difficulty of Intrusion Detection*, *ACM TISSEC* 3(3):186–203 | https://doi.org/10.1145/357830.357849 | Citation & DOI verified |
| **Kephart & White (1991)** | J. O. Kephart, S. R. White (1991) | *Directed-Graph Epidemiological Models of Computer Viruses*, *IEEE S&P*, pp. 343–359 | https://doi.org/10.1109/RISP.1991.130801 | Citation & DOI verified |

---

## 2. Recent Security, Infostealer & LLM-for-Security Papers (2025–2026)

| Short Name | Authors (Year) | Title & Venue | Canonical URL / DOI | What We Pulled & Status |
| :--- | :--- | :--- | :--- | :--- |
| **NIST SP 800-61r3** | A. Nelson, S. Rekhi, M. Souppaya, K. Scarfone (Apr 3, 2025) | *Incident Response Recommendations and Considerations for Cybersecurity Risk Management: A CSF 2.0 Community Profile* | https://doi.org/10.6028/NIST.SP.800-61r3 | DOI, date, authors, CSF 2.0 framing verified |
| **Pazmiño Ortiz et al. (2025)** | L. A. Pazmiño Ortiz, I. F. Maldonado Soliz, V. K. Guevara Balarezo (Aug 2025) | *The Adaptive Ecosystem of MaaS-Driven Cookie Theft: Dynamics, Anticipatory Analysis Concepts, and Proactive Defenses*, *Future Internet* 17(8):365 | https://doi.org/10.3390/fi17080365 | DOI, authors, cookie/session replay synthesis verified |
| **Kramer et al. (SOUPS 2025)** | D. Kramer, L. Rosique, A. Narotam, E. Bursztein, P. G. Kelley, K. Thomas, A. Woodruff (2025) | *Integrating Large Language Models into Security Incident Response*, USENIX SOUPS 2025 | `usenix.org` SOUPS 2025 proceedings | **`N = 18` analysts, `50` real-world incidents**; **35%** critical omissions, **42%** factual inaccuracies (standalone); collaborative mode reduced effort |
| **Agent-Lock (NDSS WOSOC 2026)** | Samuel Addington (CSU Long Beach / UIUC, 2026) | *Bounded Autonomy in the SOC: Mitigating Hallucinations in Agentic Incident Response via Neurosymbolic Guardrails*, NDSS WOSOC 2026 | `ndss-symposium.org` WOSOC 2026 | Author, workshop, guardrail framing verified |
| **CHASE (2026)** | T. Toda, T. Mori (2026) | *CHASE: LLM Agents for Dissecting Malicious PyPI Packages*, arXiv | https://arxiv.org/abs/2601.06838 | **`3,000` pkgs (500 mal / 2,500 ben); `98.4%` recall, `0.08%` FPR, `4.5 min` median** |
| **Trident (2026)** | R. Saul, J. Jiang, E. Chia, D. Wagner (Apr/Aug 2026) | *Trident: Improving Malware Detection with LLMs and Behavioral Features*, arXiv | https://arxiv.org/abs/2605.00297 | **Table 1 (BODMAS): Recall `0.964`, F1 `0.982`, FPR `0.0003`** (vs rules `0.0160`) |
| **MalEval (2025)** | X. Zheng, X. Qian, Y. He, S. Yang, L. Cavallaro (2025) | *Is "Knowing It's Malicious" Enough? Evaluating LLMs for Fine-Grained Malware Behavior Auditing*, arXiv / ISSTA | https://arxiv.org/abs/2509.14335 | Diagnostic fine-grained auditing benchmark |
| **MaLAware (2025)** | B. Saha, N. Rani, S. K. Shukla (2025) | *MaLAware: Automating the Comprehension of Malicious Software Behaviours using Large Language Models (LLMs)*, arXiv | https://arxiv.org/abs/2504.01145 | **`133` samples, 5 LLMs:** Qwen2.5-7B (`ROUGE-1 0.3876`, `BERTScore F1 0.6359`), Mistral-7B (`Distinct-2 0.7697`) |
| **Iqbal et al. (2024)** | A. Iqbal, M. N. Aman, R. Rejendran, B. Sikdar (2024) | *Unveiling the Connection Between Malware and Pirated Software in Southeast Asian Countries: A Case Study*, *IEEE OJCS* | `computer.org` / UNL Digital Commons | **`N = 750` pirated samples** across 8 countries; **`35%` Trojans, `34%` adware** (7 AV engines) |
| **Yamagishi et al. (2024)** | R. Yamagishi, S. Fujii, T. Mori (Jul 2024) | *Users Feel Guilty: Measurement of Illegal Software Installation Guide Videos on YouTube for Malware Distribution*, arXiv | https://arxiv.org/abs/2407.16132 | *MalTube* / *VIPER*; empirical evidence for piracy-related under-reporting bias |
| **FTC Consumer Sentinel (2024–2025)** | Federal Trade Commission (2025–2026) | *Consumer Sentinel Network Data Book 2024 & 2025* | `ftc.gov` | `2024`: `$12.5B`, median `$497–$498`; `2025`: `~3M` reports, **`$15.8–$15.9B`**, **median `$414`** (~50× below IC3 mean!) |
| **Jelodar et al. (2025)** | H. Jelodar, S. Bai, P. Hamedi, H. Mohammadian, R. Razavi-Far, A. Ghorbani (2025) | *Large Language Model (LLM) for Software Security: Code Analysis, Malware Analysis, Reverse Engineering*, arXiv | https://arxiv.org/abs/2504.07137 | Title, authors, arXiv ID verified |
| **EMBER2024 (2025)** | R. J. Joyce, G. Miller, P. Roth, R. Zak, E. Zaresky-Williams, H. Anderson, E. Raff, J. Holt (2025) | *EMBER2024 — A Benchmark Dataset for Holistic Evaluation of Malware Classifiers*, arXiv | https://arxiv.org/abs/2506.05074 | Verified (3,238,315 files; 6,315 evasive set; 2,568 features) |

---

## 3. Government, Industry Threat Reports, Piracy, AV Labs & Pricing

| Source | Primary Site / Link | Key Figures Collected | Verification Caveat |
| :--- | :--- | :--- | :--- |
| **FBI IC3 Annual Reports (2008–2025)** | https://www.ic3.gov/ | 18-yr complaints & losses (`275,284 / $265M` → `1,008,597 / $20.877B`); **2025 exact breakdown:** Phishing `191,561` (`$215.84M`), Extortion `89,129` (`$122.50M`), Personal data breach `67,456` (`$1.315B`), Ransomware `$32.32M` (direct extortion only), **~85% (`$17.7B`)** fraud vs technical exploits; AI-related `22,364` (`~$893M`); Foreign: Canada `7,479` (#1), India `5,879` (#2), Japan `5,764` (#3), UK `4,106` (#4), Germany `3,056` | `2010` $ loss not published; verify India/Japan order in official PDF table; 2026 report due early 2027 |
| **ITRC Data Breach Reports (2008–2025)** | https://www.idtheftcenter.org/ | 18-yr U.S. data compromises (`449` → `3,322`) | `2011` (`419/421`) & `2016` (`1,091/1,093`) vary slightly across revisions |
| **AV-Comparatives (Feb–May & Jul–Oct 2026)** | https://av-comparatives.org/tests/real-world-protection-test-july-october-2026/ | **All 20 Feb–May vendors rostered** (7 `ADVANCED+`); engine families mapped; FPs added (Quick Heal `6`, Panda `27`, VIPRE `3`, Sophos `4`). **Jul–Oct 2026:** 9 `ADVANCED+` (Avast/AVG/Norton **100%**, **Kaspersky 99.5% [398/400]**, Bitdefender **99.0%/1 FP**, ESET, F-Secure, McAfee, Total Defense); **Defender 97.3% (389/400, 28 FP)** | Extract remaining blocked/FP cells directly from both official PDFs |
| **AV-TEST / AV-ATLAS (2008–2026)** | https://www.av-test.org/ | `2010: ~29.9–50M+`, `2015: ~452–500M` (`143.9M` new), `2016: 115.1M` new, `2018: 105M+` new, `2019: 114.3M` new, `2020: ~700–1,130M` (scope-dependent), `2021: ~150M` new, `2024–2026: ~1.38–1.62B+`, `450k+/day` | Verify exact December snapshots & scope definitions (core malware vs PUA) |
| **India CERT-In / MeitY (2022–2025)** | https://www.pib.gov.in/ | `13.91L` (2022) → `15.92L` (2023) → `20.41L` (2024) → `29.44L` (2025, +44% YoY) | Verify against parliamentary reply PDFs |
| **India I4C / NCRP (2022–2025)** | https://cybercrime.gov.in/ | Fraud losses `₹2,290–2,350 Cr` (2022) → `₹22,845–22,849 Cr` (2024) → `₹19,812–22,495 Cr` (2025) | Ranges vary slightly across snapshots |
| **India NCRB *Crime in India* (2020–2024)** | `ncrb.gov.in` | `2020: 50,035`, `2021: 52,974`, `2022: 65,893`, `2023: 86,420`, **`2024: 101,928`** (`7.3/lakh pop`, ~69–72% fraud) | Verified via Indian Express / NCRB summary; check official PDF tables |
| **Chainalysis Crypto Crime (2020–2026)** | https://www.chainalysis.com/ | On-chain ransomware: `~$692M` (2020), `$765–983M` (2021), `~$457M` (2022), `$1.1–1.25B` (2023, Cl0p/MOVEit), `~$892M` (2024), **`~$820M` (2025, −8% YoY, 2026 report)** | Totals revise upward with late wallet attribution |
| **Microsoft Digital Defense Report (2025–2026)** | https://www.microsoft.com/ | US `#1` (~24–25%), UK `#2`, Israel top 3–5, **India `#8` (~2.3%, 2025) → `#7` (~2.5%, tied Japan, 2026)**; May 2025 Lumma takedown (`394k+` PCs in 2 mo, `~2,300` C2 domains) | Verify primary MDDR PDF tables |
| **Verizon DBIR (2025–2026)** | https://www.verizon.com/business/resources/reports/dbir/ | **2025:** `12,195` confirmed breaches, `139` countries, `46%` unmanaged/BYOD. **2026:** `22,000+` breaches (`31,000+` incidents), `145` countries; motives (`88–98%` financial), malware `63%`, ransomware `44%→48%`, vuln exploit `31%`, prior stealer leak `73%` (1 yr) / `50%` (95 days) | Verify exact annual PDF footnotes |
| **IBM X-Force (2025–2026) & Cost of Breach** | https://www.ibm.com/reports/threat-intelligence | **2025 X-Force:** `+84%` YoY infostealer phishing, `~30%` valid accounts. **2026 X-Force:** **`40%` vuln exploitation (#1)**, `+44%` public-facing apps, **`>300,000` ChatGPT creds** exposed by infostealers. Breach cost: `$4.88M` (2024) / `$4.44M` (2025, India ~263 days) | Verified via IBM summaries |
| **Kaspersky Gaming & Threat Telemetry** | https://www.kaspersky.com/ | **`>19M` attempted game/crack/mod attacks (Apr 1, 2024 – Mar 31, 2025)**; `~500k` new malicious files/day; stealers `+59% YoY`, spyware `+51% YoY` | Annual bulletin edition year to check in PDF |
| **Digital Citizens Alliance / RiskIQ** | `digitalcitizensalliance.org` | ***Digital Bait* (late 2015):** ~30–33% (1 in 3) piracy sites expose malware (**28×** mainstream); follow-up *Dangerous Partners* (Jul 2016) | Landmark historical baseline (note 2015 date!) |
| **Mandiant M-Trends (2024–2026)** | Google Cloud / Mandiant | Global median dwell time: `10` (2024) → `11` (2025) → `14` days (2026) | Verify PDF citations |
| **MUSO Global Piracy (2023–2025)** | https://www.muso.com/ | `229.4B` (2023) → `216.3B` (2024, −5.72%) → `185.6B` (2025, −14.2%); 2024 top: US `26.68B`, India `17.56B`, Russia `15.40B`, Indonesia `12.11B` | Pending 2025 country breakdown |
| **Consumer AV Pricing (2026, USD & INR)** | Vendor stores (`bitdefender.in`, `kaspersky.co.in`, `norton.com`, `eset.com`) | US MSRP/promos `$22–$180/yr`; India regional keys `₹350–₹5,390/yr` (`~$4–$65/yr`); Defender `$0/₹0` | Promotional vs renewal rates noted in `data/consumer_av_pricing_2026.csv` |
| **LOLBAS / BODMAS / SOREL-20M** | `lolbas-project.github.io`, `whyisyoung.github.io/BODMAS/`, `github.com/sophos/SOREL-20M` | LOLBAS `245` entries; BODMAS `134,435` files; SOREL-20M `~20M` PEs | Snapshot metadata |

---

## 4. Local Case Study Evidence (Author's PC, `$N = 1$`)
- **Date range:** Oct 29, 2026 (staging timestamp) → Dec 23–24, 2026 (triage & cleanup; **55-day gap**).
- **Removed artifacts:** Scheduled tasks `\SearchHost` and `\spoolsv`; loader directories under `WebCache\NuGetFrameworks`, `Notifications\Antlr3Runtime`, `Protect\Antlr3Runtime`, and `Renesas\USB3 Runtime` (with `INetCache\Antlr3Runtime` already absent).
- **Defender detections:** `Trojan:BAT/Runner.SUR!MTB` (`build.cmd`), `VirTool:Script/Embiltarg.A` (`Build.targets`), earlier `PUABundler:Win32/uTorrent_BundleInstaller` (`D:\Games\utweb_installer.exe`).
- **Unresolved unknowns:** Admin-only Defender exclusions unchecked; 17.2–19.4 MB opaque `Resources.resx` blobs not decrypted; `hosts` fake-FitGirl entries (`109.94.209.70`) and `btweb` startup entry left untouched (**caveat:** legitimate FitGirl repack installers optionally write `hosts` entries to *block/redirect* fake clone domains, while malware also modifies `hosts`—exact target IP ownership must be checked!).
