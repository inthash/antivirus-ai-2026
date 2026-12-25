# Baseline Mathematical Model & Side-by-Side Learning Plan

> **Important rule:** This file is a **clean baseline blueprint**—**zero made-up simulation outputs, zero arbitrary placeholder numbers**. Every equation separates:
> - **Observed data** (from `data/*.csv`)
> - **Unknown / latent parameters** (which *we* will choose, bound, or vary together via sensitivity analysis)
> - **Exact math & Python tools** to learn and code alongside each step.

---

## Architecture Overview

```text
Level 0: Probability Space & Data Hygiene (Empirical vs. Latent vs. Censored)
   │
Level 1: Exact Binomial CIs, Fisher vs. Paired McNemar Tests, Power Theorem (n = 400!)
   │
Level 2: Bayes' Theorem — (a) Base-Rate Fallacy (PPV), (b) Residual-Risk Floor after k Clean Scans
   │
Level 3: Correlated Multi-Layer Failure (AV ∩ AI) & Shared Engine Families (ρ ∈ [0, 1])
   │
Level 4: Survival Analysis & Competing Risks (Exfiltration Time vs. Detection Dwell Time)
   │
Level 5: Decision Economics — Break-Even AV Price L* (USD & INR) + Gordon–Loeb (1/e Theorem)
   │
Level 6: Markov Chain & POMDP Optimal Stopping ("Clean Upper Layer" vs. "Wipe & Reimage")
   │
Level 7: Stretch — Stackelberg Security Game (Malacaria et al., Dec 2026, arXiv:2612.30606)
```

---

## Level 0 — Probability Space & Observation Limits

Define a host over one year (or one risky download event) on a probability space $(\Omega, \mathcal{F}, \mathbb{P})$:

- **Exposure event** $E \in \{0, 1\}$: user encounters/runs a malicious installer (e.g., pirated game, crack, fake update). Rate $p_E = \mathbb{P}(E=1)$ (or Poisson arrival rate $\lambda_E$ exposures/year).
- **Initial block indicator** $B_j \in \{0, 1\}$ for AV product $j$, with true block probability $p_j = \mathbb{P}(B_j = 1 \mid E = 1)$ and miss probability $m_j = 1 - p_j$.
- **Observability partition** of the compromise space: $\Omega_{\text{inf}} = \Omega_U \sqcup \Omega_K$, where:
  - $\Omega_U$: **user-mode observable** persistence (`AppData`, scheduled tasks, startup keys) with fraction $c = \mathbb{P}(\Omega_U \mid \text{infected})$.
  - $\Omega_K$: **hidden/opaque** persistence (admin exclusions, kernel/driver/bootkit, encrypted blobs like `Resources.resx`) with fraction $1 - c$.
- **Censoring & reporting bias:** Real-world crime totals (FBI IC3, NCRB, I4C/NCRP) record **reported** events $Y_{\text{rep}} = \mathbf{1}_{\text{reported}} \cdot Y_{\text{true}}$. Never equate reported counts with total true incidence!

**What to learn & use:**
- Probability axioms, indicator random variables, conditional probability, law of total probability (*Stat 110* Ch. 1–2; *Measure Theory* intuition on measurable partitions).
- Python: `pandas` / `csv`, data validation, handling missing values (`NaN`).

---

## Level 1 — Binomial Inference & Paired Testing (AV-Comparatives, $n = 400$)

Given $K_j \sim \operatorname{Binomial}(n, p_j)$ blocked out of $n = 400$ live tests:

1. **Wilson score 95% CI** for $\hat{p}_j = K_j / n$ (preferred over Wald when $\hat{p}_j \approx 1$!):
   $$\frac{\hat{p} + \frac{z^2}{2n} \pm z\sqrt{\frac{\hat{p}(1-\hat{p})}{n} + \frac{z^2}{4n^2}}}{1 + \frac{z^2}{n}}, \qquad z = \Phi^{-1}(0.975) \approx 1.96.$$
   *(Bonus exact alternative: Clopper–Pearson interval via the Beta distribution: $\operatorname{Beta}(\alpha/2; k, n-k+1)$ and $\operatorname{Beta}(1-\alpha/2; k+1, n-k)$.)*
2. **Unpaired vs. Paired Comparison:**
   - **Fisher's exact test** treats two vendors' $2\times 2$ tables as **independent** samples (valid for *longitudinal* comparisons like Defender Feb–May vs. Jul–Oct, since URL sets differ).
   - **McNemar's test** (used by Marchetto, 2026!) is the **correct test for two vendors in the same cycle**, because both run on the *same* $n = 400$ test URLs: let $b$ = A blocks & B misses, $c$ = A misses & B blocks; exact $p$-value uses $b \sim \operatorname{Binomial}(b+c, 1/2)$!
   - *Key data gap:* Without the per-URL pass/fail matrix, we can only compute **worst-case bounds** on $b, c$ given margins $K_A, K_B$ (a super clean discrete-math / Fréchet–Hoeffding bound exercise!).
3. **Sample-Size / Power Theorem (to prove & plot together!):**
   How large must $n$ be to distinguish $p_1 = 0.998$ (Kaspersky) from $p_2 = 0.990$ (Defender) at power $1-\beta = 0.80$ and $\alpha = 0.05$?
   $$n \approx \frac{\left(z_{\alpha/2}\sqrt{2\bar{p}(1-\bar{p})} + z_\beta\sqrt{p_1(1-p_1)+p_2(1-p_2)}\right)^2}{(p_1 - p_2)^2}.$$
   *Plug it in yourself when we code Level 1!* Spoiler intuition: it's way bigger than $400$!

**Data binding:** `data/av_comparatives_2026.csv` ($n = 400$, exact $K_j$ for 17 Feb–May & 5 Jul–Oct vendors).  
**What to learn & use:** Binomial/Beta distributions, hypothesis testing, Fisher/McNemar, statistical power (*Stat 110* Ch. 3–4, 8; Wasserman Ch. 10). Python: `scipy.stats.fisher_exact`, `scipy.stats.binomtest`, `numpy`.

---

## Level 2 — Bayes' Theorem: Two Crucial Failure Modes

### 2A. Base-Rate Fallacy (Axelsson, 2000)
Let $M$ = event is genuinely malicious with prior base rate $q = \mathbb{P}(M)$, $\text{TPR} = \mathbb{P}(\text{Alert}\mid M)$, $\text{FPR} = \mathbb{P}(\text{Alert}\mid M^c)$:
$$\operatorname{PPV}(q) = \mathbb{P}(M \mid \text{Alert}) = \frac{q \cdot \text{TPR}}{q \cdot \text{TPR} + (1 - q)\cdot \text{FPR}}.$$
If a user triggers $N_{\text{ben}}$ benign actions/day, expected false alarms/day = $N_{\text{ben}} \cdot \text{FPR}$. Even tiny FPRs swamp alerts when $q \ll 1$ (explaining why Trend Micro's `83 FP` and Malwarebytes' `39 FP` hurt usability so heavily!).

### 2B. Residual-Risk Floor After $k$ Clean User-Mode Checks
Suppose before scanning, host infection prior is $\pi_0 = \mathbb{P}(H_1)$. Each clean user-mode check/scan $S_i = 0$ (assuming conditional independence on $\Omega_U$ and zero false alarms for $H_0$):
- If infected in $\Omega_U$ (prob $c$): misses with false-negative rate $\beta$.
- If infected in $\Omega_K$ (prob $1 - c$): **always** looks clean (miss prob $= 1$!).
By Bayes' theorem, after $k$ clean user-mode checks $C_k$:
$$\mathbb{P}(H_1 \mid C_k) = \frac{\pi_0 \big(c\beta^k + (1 - c)\big)}{\pi_0 \big(c\beta^k + (1 - c)\big) + (1 - \pi_0)} \;\xrightarrow{k \to \infty}\; \frac{\pi_0(1 - c)}{\pi_0(1 - c) + (1 - \pi_0)} > 0.$$
*(Theorem idea: Even infinitely many clean user-mode AI/AV scans CANNOT drive compromise probability to zero whenever $1 - c > 0$!)*

**Data binding:** Empirical `false_positives` in `av_comparatives_2026.csv`; **real measured FPRs from `consumer_loss_and_ai_benchmarks_2026.csv`** (*Trident* `0.0003` vs. behavioral rules `0.0160` — **53× drop!**; *CHASE* `0.0008`); Kramer et al. (2025) `35%` omissions / `42%` inaccuracies motivate nonzero $\beta$ and noisy alerts; unknowns to vary: $q, \pi_0, c, \beta$.  
**What to learn & use:** Bayes' rule, odds form (posterior odds = prior odds × likelihood ratio), monotone limits. Python: `numpy` vectorized grids + `matplotlib` sensitivity heatmaps.

---

## Level 3 — Correlated Failure & Shared AV Engines

Let $X_1, X_2 \in \{0, 1\}$ denote miss indicators ($1 =$ misses the malware) with marginal miss rates $m_1 = 1 - p_1$, $m_2 = 1 - p_2$, and Pearson correlation $\rho = \operatorname{Corr}(X_1, X_2) \in [\rho_{\min}, \rho_{\max}]$:
$$\mathbb{P}(X_1 = 1 \text{ and } X_2 = 1) = m_1 m_2 + \rho\sqrt{p_1 m_1 p_2 m_2}.$$

**Why our 2026 data makes this concrete:**
- **Shared-engine clustering:** In `data/av_comparatives_2026.csv`, **Avast/AVG/Norton** (`Gen Digital`), **Bitdefender/G DATA/Total Defense/VIPRE** (`Bitdefender`), and **F-Secure/Fortect/TotalAV** (`Avira`) share core engines → **$\rho \approx 1$** inside a family! (Echoes **Zhu et al., USENIX Security 2020**.)
- **AV + AI triage:** Even for Defender + an LLM agent, both may miss obfuscated/encrypted payloads (`Resources.resx`) or living-off-the-land scripts (`MSBuild.exe`) → $\rho > 0$.
- **Independent-layer upper bound** ($\rho = 0$) is a *best case*, never a safe assumption! (Also verify Fréchet–Hoeffding bounds: $\max(0, m_1+m_2-1) \le \mathbb{P}(X_1=X_2=1) \le \min(m_1, m_2)$.)

**What to learn & use:** Covariance of Bernoulli RVs, Fréchet–Hoeffding bounds, Gaussian/Clayton copulas (optional stretch). Python: `numpy`, correlation matrices, `seaborn`/matplotlib contour plots.

---

## Level 4 — Survival Analysis & Competing Risks (The Exfiltration Race)

Let $T_{\text{exfil}}$ = time from payload execution to credential/cookie exfiltration, and $T_{\text{detect}}$ = time until AV/user/AI detects and stops it.
In the simplest Markovian baseline ($T_{\text{exfil}} \sim \operatorname{Exp}(\lambda_E) \perp T_{\text{detect}} \sim \operatorname{Exp}(\lambda_D)$, means $\mu_E = 1/\lambda_E$, $\mu_D = 1/\lambda_D$):
$$\mathbb{P}(T_{\text{exfil}} < T_{\text{detect}}) = \frac{\lambda_E}{\lambda_E + \lambda_D} = \frac{\mu_D}{\mu_E + \mu_D}.$$
**General (non-exponential) formula** using survival functions $S_D(t) = \mathbb{P}(T_{\text{detect}} > t)$ and hazard rates $h(t)$:
$$\mathbb{P}(T_{\text{exfil}} < T_{\text{detect}}) = \int_0^\infty f_E(t)\,S_D(t)\,dt.$$
*(Why generalize? Infostealers are **not** memoryless—they burst quickly right after execution; Weibull or log-normal $T_{\text{exfil}}$ is more realistic!)*

**Data binding:** Author's local dwell gap = **55 days** (`Oct 29 → Dec 23, 2026`); Mandiant *M-Trends* median = **10 / 11 / 14 days** (2024–2026); Verizon DBIR prior stealer leak to ransomware = **50% within 95 days** (gives a real empirical hazard quantile!).  
**What to learn & use:** Exponential/Weibull distributions, memorylessness, CDF/PDF/survival/hazard functions, integration (*Stat 110* Ch. 5; ODE survival equations). Python: `scipy.integrate.quad`, `scipy.stats.weibull_min`.

---

## Level 5 — Economics: Break-Even Inequality & Gordon–Loeb (2002)

### 5A. Consumer Break-Even Rule (Paid AV vs. Free Defender)
Let $\lambda_E$ = risky download exposures/year, $\Delta p = p_{\text{paid}} - p_{\text{Def}}$, $L$ = expected loss per unblocked compromise, $C_{\text{AV}}$ = annual price difference (`data/consumer_av_pricing_2026.csv`):
$$\text{Buy paid AV iff } \quad \lambda_E \cdot \Delta p \cdot L > C_{\text{AV}} \quad \Longleftrightarrow \quad L > L^* = \frac{C_{\text{AV}}}{\lambda_E \cdot \Delta p}.$$
*(We will plug in **real India prices `₹350–₹1,794/yr` (~`$4–$22`)** AND **US MSRP `$30–$110/yr`**, and also test $\Delta p$ across the **Wilson 95% CI**, including $\Delta p = 0$!)*

### 5B. Gordon–Loeb (2002) Optimal Investment ($1/e$ Theorem)
Minimize total expected cost $C(z) = z + S(z, v) \cdot L$, where $v \in [0, 1]$ is baseline vulnerability and $S(z, v)$ is breach probability after spending $z$. Under Gordon–Loeb's regularity conditions (e.g., Class I: $S(z, v) = v^{\alpha z + 1}$, Class II: $S(z, v) = v/(\alpha z + 1)^\beta$):
$$z^*(v) \le \frac{1}{e}\,v\,L \approx 0.368\,v\,L.$$
*(Math major exercise: differentiate $C(z)$, check convexity $C''(z) > 0$, solve FOC for $z^*(v)$, and prove the global bound $\sup_{v,\alpha} \frac{z^*(v)}{vL} \le \frac{1}{e}$!)*

**Data binding:** `data/consumer_av_pricing_2026.csv` ($C_{\text{AV}}$), **`data/consumer_loss_and_ai_benchmarks_2026.csv` (FTC 2025 median `$414` vs. IC3 2025 mean `$20,702` — a ~50× heavy-tail skew!)**, `data/india_cybercrime_and_stealer_economics.csv` (MaaS prices & log prices `$1–$100+`). *(Crucial: plug in **both** FTC median `$414` and IC3 mean `$20,702`, because heavy right tails make mean-based decisions wildly different from typical-consumer decisions!)*  
**What to learn & use:** Single-variable & convex optimization, Lagrangians/KKT conditions, elasticity, heavy-tailed loss expectations (mean vs median!). Python: `scipy.optimize.minimize_scalar`, `numpy`.

---

## Level 6 — Markov Chain & Optimal Stopping ("Clean" vs. "Wipe & Reimage")

Discrete-time Markov chain $(X_t)_{t \ge 0}$ on states:
$$\mathcal{S} = \{\text{Clean},\; \text{Staged}_U,\; \text{Staged}_K,\; \text{Exfiltrated},\; \text{Ransomware/Severe}\}$$
with absorbing or reset transitions under actions $a \in \{\text{Wait/Ignore},\; \text{User-Mode Clean},\; \text{Full OS Wipe + Token Revoke}\}$.

Under **partial observability** (the user cannot see $\Omega_K$ directly!), track belief $b_t = \mathbb{P}(\text{still infected} \mid \text{history up to } t)$ (from Level 2B).
**Threshold Optimal-Stopping Rule** (single-shot baseline):
$$\text{Wipe \& Reimage iff } \quad b_t \cdot L_{\text{persist}} > C_{\text{wipe}},$$
where $C_{\text{wipe}}$ is the time/hassle cost of reinstalling Windows + backing up non-executable data, and $L_{\text{persist}}$ is the expected future loss from hidden persistence. *(Extension: finite/infinite-horizon Bellman equation $V(b) = \min\{C_{\text{wipe}},\; c_{\text{wait}} + b\cdot \ell + \gamma \mathbb{E}[V(b')]\}$!)*

**What to learn & use:** Markov chains, transition matrices $P$, absorbing probabilities $(I - Q)^{-1}R$, Bellman equations / dynamic programming. Python: `numpy.linalg.solve`, value iteration (~30 lines of Python!).

---

## Level 7 — Stretch Goal (Publication Tier): Stackelberg Game
Two-player sequential game (Leader = Defender choosing sensor/AV/AI threshold + hygiene; Follower = Attacker choosing obfuscation/LOLBin/infostealer strategy), drawing on **Malacaria, Zhang & Ho (Dec 18, 2026, arXiv:2612.30606)** — linking **Quantitative Information Flow (QIF)** / Bayesian risk reduction to what extra telemetry (e.g., admin Defender exclusions, Sysmon, AI triage) is actually worth.

---

## Side-by-Side Study & Coding Order (Zero-to-Working Python)

| Session | Math Concept to Master | Python Tool to Practice | Project File We'll Build Together |
| :---: | :--- | :--- | :--- |
| 1 | Binomial, Wilson/Clopper–Pearson CIs, Fisher vs. McNemar | `csv`, `numpy`, `scipy.stats` | `src/level1_av_stats.py` |
| 2 | Bayes' theorem, odds form, limits (residual floor) | Vectorized arrays, `matplotlib` | `src/level2_bayes_risk.py` |
| 3 | Correlation $\rho$, Fréchet–Hoeffding bounds, shared engines | Correlation matrix, heatmaps | `src/level3_dependence.py` |
| 4 | Survival/hazard functions, competing risks (Exp + Weibull) | `scipy.integrate.quad` | `src/level4_exfil_race.py` |
| 5 | Break-even $L^*$, Gordon–Loeb proof ($1/e$ theorem) | `scipy.optimize` | `src/level5_economics.py` |
| 6 | Markov chain, belief update, Bellman optimal stopping | `numpy.linalg`, value iteration | `src/level6_optimal_stop.py` |

*(Bonus: If you're revising **NBHM / GATE Math**, Levels 1–6 directly reinforce Probability & Statistics, Real Analysis/Calculus optimization, Linear Algebra `$(I-Q)^{-1}$`, and Basic Game Theory/LP!)*

---

## 3 Decisions Waiting For You When You're Back
1. **First coding target:** Start at **Level 1** (`level1_av_stats.py`: Wilson CIs + power theorem + McNemar bounds) or jump to **Level 5A** (India vs US break-even AV price $L^*$)?
2. **Personal loss vector $L$:** What rough range should we use in sensitivity plots for an individual/student PC (e.g., `₹5,000–₹2,00,000` / `$50–$2,500`) alongside the enterprise IC3 mean (`~$20,702`)?
3. **GitHub sync preference:** Do you want `src/level1_...py` pushed to `inthash/antivirus-ai-2026` as *we* build each level step-by-step (no prebuilt mystery plots)?
