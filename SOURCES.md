# Complete Sources & Verification Registry

This file lists **every paper, benchmark, dataset, threat report, and local log** currently used in `av_relevance_2026`, along with direct canonical URLs/DOIs and exact verification status. No data point should enter the final paper without being verified against the primary PDF or dataset.

---

## 1. Foundational Academic Papers (Cybersecurity Theory & Math)

| Short Name | Authors (Year) | Title & Venue | Canonical URL / DOI | Verification Status |
| :--- | :--- | :--- | :--- | :--- |
| **Gordon & Loeb (2002)** | L. A. Gordon, M. P. Loeb (2002) | *The Economics of Information Security Investment*, ACM TISSEC 5(4):438–457 | https://doi.org/10.1145/581271.581274 | Citation, DOI, and $1/e$ theorem verified via web search |
| **Axelsson (2000)** | S. Axelsson (2000) | *The Base-Rate Fallacy and the Difficulty of Intrusion Detection*, ACM TISSEC 3(3):186–203 | https://doi.org/10.1145/357830.357849 | Citation, DOI, and Bayes formula verified via web search |
| **Kephart & White (1991)** | J. O. Kephart, S. R. White (1991) | *Directed-Graph Epidemiological Models of Computer Viruses*, IEEE S&P, pp. 343–359 | https://doi.org/10.1109/RISP.1991.130801 | Citation and DOI verified via web search |
| **Botacin et al. (2020)** | M. Botacin, F. Ceschin, P. de Geus, A. Grégio (2020) | *We Need to Talk About AntiViruses: Challenges & Pitfalls of AV Evaluations*, Computers & Security 95:101859 | https://doi.org/10.1016/j.cose.2020.101859 | Citation, DOI, and key pitfalls verified via web search |

---

## 2. Recent Security, Infostealer & LLM-for-Security Papers (2025–2026)

| Short Name | Authors (Year) | Title & Venue | Canonical URL / DOI | What We Pulled & Status |
| :--- | :--- | :--- | :--- | :--- |
| **NIST SP 800-61r3** | A. Nelson, S. Rekhi, M. Souppaya, K. Scarfone (Apr 3, 2025) | *Incident Response Recommendations and Considerations for Cybersecurity Risk Management: A CSF 2.0 Community Profile* | https://doi.org/10.6028/NIST.SP.800-61r3 | DOI, date, authors, CSF 2.0 shift verified |
| **Pazmiño Ortiz et al. (2025)** | L. A. Pazmiño Ortiz, I. F. Maldonado Soliz, V. K. Guevara Balarezo (Aug 2025) | *The Adaptive Ecosystem of MaaS-Driven Cookie Theft: Dynamics, Anticipatory Analysis Concepts, and Proactive Defenses*, MDPI *Future Internet* 17(8):365 | https://doi.org/10.3390/fi17080365 | DOI, authors, cookie/session replay synthesis verified |
| **Kramer et al. (SOUPS 2025)** | D. Kramer, L. Rosique, A. Narotam, E. Bursztein, P. G. Kelley, K. Thomas, A. Woodruff (2025) | *Integrating Large Language Models into Security Incident Response*, USENIX SOUPS 2025 | Search USENIX SOUPS 2025 proceedings | **35%** critical omissions, **42%** factual inaccuracies (verify exact table in PDF) |
| **Agent-Lock (NDSS 2026)** | *TODO: verify author list* (2026) | *Bounded Autonomy in the SOC: Mitigating Hallucinations in Agentic Incident Response via Neurosymbolic Guardrails*, NDSS 2026 | Search `ndss-symposium.org` 2026 | Core neurosymbolic guardrail pattern summarized; **need exact PDF/authors** |
| **CHASE (2026)** | T. Toda, T. Mori (2026) | *CHASE: LLM Agents for Dissecting Malicious PyPI Packages*, arXiv | https://arxiv.org/abs/2601.06838 | Title, authors, arXiv ID verified; need exact recall/FP numbers from PDF |
| **Trident (2026)** | R. Saul, J. Jiang, E. Chia, D. Wagner (Apr/Aug 2026) | *Trident: Improving Malware Detection with LLMs and Behavioral Features*, arXiv | https://arxiv.org/abs/2605.00297 | Title, authors, UC Berkeley, arXiv ID verified; need exact drift tables from PDF |
| **MalEval (2025)** | X. Zheng, X. Qian, Y. He, S. Yang, L. Cavallaro (2025) | *Is "Knowing It's Malicious" Enough? Evaluating LLMs for Fine-Grained Malware Behavior Auditing*, arXiv | https://arxiv.org/abs/2509.14335 | Title, authors, arXiv ID verified |
| **MaLAware (2025)** | B. Saha, N. Rani, S. K. Shukla (2025) | *MaLAware: Automating the Comprehension of Malicious Software Behaviours using Large Language Models (LLMs)*, arXiv | https://arxiv.org/abs/2504.01145 | Title, authors, arXiv ID verified |
| **Jelodar et al. (2025)** | H. Jelodar, S. Bai, P. Hamedi, H. Mohammadian, R. Razavi-Far, A. Ghorbani (2025) | *Large Language Model (LLM) for Software Security: Code Analysis, Malware Analysis, Reverse Engineering*, arXiv | https://arxiv.org/abs/2504.07137 | Title, authors, arXiv ID verified |
| **EMBER2024 (2025)** | R. J. Joyce, G. Miller, P. Roth, R. Zak, E. Zaresky-Williams, H. Anderson, E. Raff, J. Holt (2025) | *EMBER2024 — A Benchmark Dataset for Holistic Evaluation of Malware Classifiers*, arXiv | https://arxiv.org/abs/2506.05074 | **3,238,315** files, **6,315** evasive challenge set, **2,568** EMBERv3 features (verify exact breakdown table in PDF) |

---

## 3. Benchmarks, Industry Threat Reports & Public Datasets

| Source | Primary Site / Search Target | Data Points Currently Recorded | Verification Caveat |
| :--- | :--- | :--- | :--- |
| **AV-Comparatives (Feb–May 2026)** | https://www.av-comparatives.org/ | 9 of 20 vendors (`n = 400` tests each): Kaspersky 99.8% (3 FP), Bitdefender 99.5% (5 FP), Avast/AVG/Norton 99.3% (5 FP), Defender 99.0% (0 FP), Malwarebytes 98.8% (39 FP), ESET 98.5% (2 FP), Trend Micro 98.3% (83 FP) | Pulled via web summaries (`prnewswire.com`, `guptadeepak.com`, `kaspersky.com`, `windowsforum.com`, `reviewbyte.in`); **add official PDF URL & remaining 11 vendors** |
| **AV-Comparatives (Jul–Oct 2026)** | https://www.av-comparatives.org/ | Microsoft Defender: 97.3% (389/400, 11 missed, 28 FP, `STANDARD`) | Pulled via Microsoft Learn / community summary citing AV-Comparatives; **verify official PDF & all other vendors** |
| **AV-TEST (2025–2026)** | https://www.av-test.org/ | Defender regularly 6/6 Protection, 18/18 overall ("Top Product"), 99.9–100% static/widespread malware | Pull exact monthly Home User test tables next |
| **IBM X-Force Threat Intelligence Index** | https://www.ibm.com/reports/threat-intelligence | +84% YoY infostealer phishing delivery; up to +180% weekly volume surge; ~1 in 3 attacks use valid accounts | **Verify exact edition year (2025 vs. 2026) and page numbers from PDF** |
| **Verizon DBIR** | https://www.verizon.com/business/resources/reports/dbir/ | 73% of ransomware victims had prior infostealer/cred leak (1 yr), 50% within 95 days; 46% of compromised systems with corp logins unmanaged/BYOD vs. 30% enterprise-licensed | **Verify exact edition year and sample size `N` from PDF** |
| **SpyCloud / Hudson Rock** | https://spycloud.com/ , https://www.hudsonrock.com/ | Billions of stolen session cookies (8–17B range reported across cycles); pirated games/cracks highlighted as primary infection vector | **Verify exact report titles, dates, and counting methodology** |
| **Malwarebytes Threat Reports** | https://www.malwarebytes.com/blog | RenPy Loader / MSBuild / Amatera Stealer campaigns disguised as pirated games | Qualitative campaign context |
| **LOLBAS Project** | https://lolbas-project.github.io/ | 245 Windows entries (136 native built-in, 82 Microsoft-signed secondary, 17 libraries, 10 scripts) | Snapshot count; check current GitHub commit count when citing |
| **BODMAS** | https://whyisyoung.github.io/BODMAS/ | 134,435 files (57,293 malware, 77,142 benign), 581 families, Aug 2019 – Sep 2020 | Dataset metadata |
| **SOREL-20M** | https://github.com/sophos/SOREL-20M | ~20M PE files (~10M disarmed) | Dataset metadata |
| **MalwareBazaar (abuse.ch)** | https://bazaar.abuse.ch/ | Live crowd-sourced malware hashes/samples (~600+ daily submissions cited) | Check live stats page for dated snapshot |

---

## 4. Local Case Study Evidence (Author's PC)
- **Date range:** Oct 29, 2026 (staging timestamp) → Dec 23–24, 2026 (AI triage & cleanup; **55-day gap**).
- **Removed artifacts:** Scheduled tasks `\SearchHost` and `\spoolsv`; loader directories under `WebCache\NuGetFrameworks`, `Notifications\Antlr3Runtime`, `Protect\Antlr3Runtime`, and `Renesas\USB3 Runtime` (with `INetCache\Antlr3Runtime` already absent).
- **Defender event signatures:** `Trojan:BAT/Runner.SUR!MTB` (`build.cmd`), `VirTool:Script/Embiltarg.A` (`Build.targets`), earlier `PUABundler:Win32/uTorrent_BundleInstaller` (`D:\Games\utweb_installer.exe`).
- **Privacy note:** Personal Windows usernames/paths have been stripped from this public-facing documentation.
- **Unresolved unknowns:** Admin-only Defender exclusions were not inspected; encrypted 17.2–19.4 MB `Resources.resx` blobs were not decrypted; `hosts` fake-FitGirl redirects (`109.94.209.70`) and `btweb` startup entry were left untouched during cleanup.
