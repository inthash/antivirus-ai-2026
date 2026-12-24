"""
Mathematical modeling, statistical testing, and publication figures for:
"Are Traditional Antiviruses Still Relevant in the 2026 AI Era?"

Reads verified empirical data from ../data/av_comparatives_2026.csv
Saves summary statistics to ../results/summary_stats.json
Saves vector PDF + 300 DPI PNG figures to ../paper/figures/

NOTE: Empirical curves use verified public figures from AV-Comparatives 2026
(and mark Microsoft Defender Jul-Oct 2026 separately). Model-sensitivity plots
(exfiltration race, correlation rho, Gordon-Loeb, Bayesian residual risk floor,
Markov/Monte Carlo scenarios) explicitly label assumed/illustrative parameters
so theoretical sensitivity is never confused with measured rates.
"""

from __future__ import annotations

import csv
import json
import math
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "av_comparatives_2026.csv"
FIG_DIR = ROOT / "paper" / "figures"
RES_DIR = ROOT / "results"
FIG_DIR.mkdir(parents=True, exist_ok=True)
RES_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update(
    {
        "font.size": 10,
        "axes.titlesize": 11,
        "axes.labelsize": 10,
        "figure.dpi": 150,
        "savefig.bbox": "tight",
        "axes.spines.top": False,
        "axes.spines.right": False,
    }
)


def wilson_ci(k: int, n: int, z: float = 1.959963984540054) -> tuple[float, float]:
    p = k / n
    denom = 1.0 + z**2 / n
    center = (p + z**2 / (2.0 * n)) / denom
    half = z * math.sqrt((p * (1.0 - p) + z**2 / (4.0 * n)) / n) / denom
    return max(0.0, center - half), min(1.0, center + half)


def load_av_data() -> list[dict]:
    rows = []
    with DATA_PATH.open(newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            r["n_tests"] = int(r["n_tests"])
            r["blocked_count"] = int(r["blocked_count"])
            r["compromised_count"] = int(r["compromised_count"])
            r["protection_pct"] = float(r["protection_pct"])
            r["false_positives"] = int(r["false_positives"])
            rows.append(r)
    return rows


def save_fig(fig: plt.Figure, stem: str) -> None:
    fig.savefig(FIG_DIR / f"{stem}.pdf")
    fig.savefig(FIG_DIR / f"{stem}.png", dpi=300)
    plt.close(fig)


def plot_av_pareto(rows: list[dict]) -> dict:
    feb_may = [r for r in rows if r["cycle"] == "2026-02_to_2026-05"]
    defender_jul = next(
        r for r in rows if r["cycle"] == "2026-07_to_2026-10" and r["vendor"] == "Microsoft"
    )
    defender_feb = next(r for r in feb_may if r["vendor"] == "Microsoft")

    # Statistical comparisons vs Microsoft Defender (Feb-May 2026) using Fisher's exact test
    comparisons = {}
    for r in feb_may:
        if r["vendor"] == "Microsoft":
            continue
        table = [
            [r["blocked_count"], r["compromised_count"]],
            [defender_feb["blocked_count"], defender_feb["compromised_count"]],
        ]
        _, p_val = stats.fisher_exact(table, alternative="two-sided")
        comparisons[r["vendor"]] = {
            "blocked": r["blocked_count"],
            "n": r["n_tests"],
            "fisher_p_vs_defender_feb_may": round(float(p_val), 4),
        }

    # Longitudinal comparison for Defender: Feb-May vs Jul-Oct 2026
    long_table = [
        [defender_feb["blocked_count"], defender_feb["compromised_count"]],
        [defender_jul["blocked_count"], defender_jul["compromised_count"]],
    ]
    _, p_long = stats.fisher_exact(long_table, alternative="two-sided")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.4))

    # Panel A: Protection rate with 95% Wilson CIs
    ordered = sorted(feb_may, key=lambda r: r["blocked_count"])
    labels = [r["vendor"] for r in ordered] + ["Microsoft\n(Jul–Oct 2026)"]
    items = ordered + [defender_jul]
    y_pos = np.arange(len(items))
    rates = np.array([100.0 * r["blocked_count"] / r["n_tests"] for r in items])
    lows, highs = [], []
    for r in items:
        lo, hi = wilson_ci(r["blocked_count"], r["n_tests"])
        lows.append(100.0 * lo)
        highs.append(100.0 * hi)
    xerr = [rates - np.array(lows), np.array(highs) - rates]
    colors = [
        "#d95f02" if r["cycle"] == "2026-07_to_2026-10"
        else ("#1b9e77" if r["vendor"] == "Microsoft" else "#4c78a8")
        for r in items
    ]
    ax1.errorbar(rates, y_pos, xerr=xerr, fmt="o", color="#222222", ecolor="#666666", capsize=3, zorder=3)
    ax1.scatter(rates, y_pos, c=colors, s=55, zorder=4)
    ax1.set_yticks(y_pos)
    ax1.set_yticklabels(labels)
    ax1.set_xlabel("Real-World Protection Rate (%) with 95% Wilson CI (n = 400)")
    ax1.set_title("A. Protection Rate Uncertainty Overlap")
    ax1.set_xlim(94.8, 100.3)
    ax1.grid(axis="x", linestyle="--", alpha=0.4)

    # Panel B: False positives vs protection rate
    for r in items:
        color = (
            "#d95f02" if r["cycle"] == "2026-07_to_2026-10"
            else ("#1b9e77" if r["vendor"] == "Microsoft" else "#4c78a8")
        )
        lbl = f"{r['vendor']}*" if r["cycle"] == "2026-07_to_2026-10" else r["vendor"]
        ax2.scatter(r["false_positives"], 100.0 * r["blocked_count"] / r["n_tests"], c=color, s=65, zorder=4)
        offset = (4, 3) if r["vendor"] not in {"AVG", "Norton", "Avast"} else (4, -10 + 7 * ["Avast", "AVG", "Norton"].index(r["vendor"]))
        ax2.annotate(lbl, (r["false_positives"], 100.0 * r["blocked_count"] / r["n_tests"]),
                     xytext=offset, textcoords="offset points", fontsize=7.5)
    ax2.set_xlabel("False Alarms (False Positives)")
    ax2.set_ylabel("Real-World Protection Rate (%)")
    ax2.set_title("B. Detection vs. False-Alarm Trade-Off")
    ax2.set_xlim(-4, 92)
    ax2.set_ylim(96.8, 100.2)
    ax2.grid(True, linestyle="--", alpha=0.4)

    fig.suptitle("AV-Comparatives 2026 Empirical Benchmark (partial table; * = Jul–Oct 2026)", y=1.02)
    save_fig(fig, "fig1_av_pareto")

    return {
        "defender_feb_may_wilson_95": [round(100 * x, 3) for x in wilson_ci(396, 400)],
        "defender_jul_oct_wilson_95": [round(100 * x, 3) for x in wilson_ci(389, 400)],
        "defender_longitudinal_fisher_p": round(float(p_long), 4),
        "fisher_vs_defender_feb_may": comparisons,
    }


def plot_base_rate_fallacy() -> None:
    """Axelsson (2000) Bayesian PPV curves as a function of prior base rate q."""
    q = np.logspace(-5, -1, 400)
    # Parameterized FPR per benign event (explicitly illustrative mapping)
    profiles = [
        ("Microsoft Defender Feb–May (TPR=0.990, FPR=1e-4*)", 0.990, 1e-4, "#1b9e77"),
        ("Paid AV typical (TPR=0.995, FPR=5e-4*)", 0.995, 5e-4, "#4c78a8"),
        ("Aggressive AV (TPR=0.988, FPR=4e-3*)", 0.988, 4e-3, "#e6ab02"),
        ("Noisy LLM heuristic (TPR=0.950, FPR=2e-2*)", 0.950, 2e-2, "#d95f02"),
    ]
    fig, ax = plt.subplots(figsize=(7.6, 4.4))
    for label, tpr, fpr, color in profiles:
        ppv = (q * tpr) / (q * tpr + (1.0 - q) * fpr)
        ax.plot(q, ppv, label=label, color=color, linewidth=2.0)
    ax.set_xscale("log")
    ax.set_xlabel("Prior Prevalence / Base Rate of Malicious Events, q")
    ax.set_ylabel("Posterior P(Malicious | Alert)  [PPV]")
    ax.set_title("Axelsson (2000) Base-Rate Fallacy: Why False-Positive Rate Dominates\n(*Illustrative per-event FPRs)")
    ax.set_ylim(-0.02, 1.03)
    ax.grid(True, which="both", linestyle="--", alpha=0.35)
    ax.legend(fontsize=8, loc="upper left")
    save_fig(fig, "fig2_base_rate_fallacy")


def plot_survival_and_dependence() -> None:
    """Panel A: Competing risks P(T_exfil < T_detect). Panel B: Correlated failure."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.0, 4.2))

    # Panel A: T_exfil ~ Exp(lambda_E), T_detect ~ Exp(lambda_D)
    mean_det_sec = np.logspace(-1, 6.8, 400)  # 0.1s to ~73 days
    lam_d = 1.0 / mean_det_sec
    for mean_exf, lbl, col in [
        (10.0, "Fast stealer (E[T_exfil] = 10 s)", "#d95f02"),
        (60.0, "1-min cookie grab (E[T_exfil] = 60 s)", "#7570b3"),
        (3600.0, "Delayed stealer (E[T_exfil] = 1 hr)", "#1b9e77"),
    ]:
        lam_e = 1.0 / mean_exf
        p_steal = lam_e / (lam_e + lam_d)
        ax1.plot(mean_det_sec, p_steal, label=lbl, color=col, linewidth=2.0)
    ax1.axvline(55 * 86400, color="#333333", linestyle=":", linewidth=1.3)
    ax1.text(55 * 86400 * 0.72, 0.25, "Case study\n55-day gap", rotation=90, va="center", ha="right", fontsize=8)
    ax1.set_xscale("log")
    ax1.set_xlabel("Mean Time to Detection / Cleanup, E[T_detect] (seconds)")
    ax1.set_ylabel("P(Exfiltration Before Detection)")
    ax1.set_title("A. Competing-Risks Race (Model Sensitivity)")
    ax1.grid(True, which="both", linestyle="--", alpha=0.35)
    ax1.legend(fontsize=8)

    # Panel B: Correlated escape probability P(miss AV and miss AI)
    rho = np.linspace(0.0, 1.0, 200)
    p1 = 0.973  # Defender Jul-Oct 2026
    for p2, lbl, col in [
        (0.95, "AI triage p_AI = 0.95", "#1b9e77"),
        (0.85, "AI triage p_AI = 0.85", "#4c78a8"),
        (0.65, "AI triage p_AI = 0.65 (SOUPS-inspired)", "#d95f02"),
    ]:
        p_both_miss = (1.0 - p1) * (1.0 - p2) + rho * math.sqrt(p1 * (1.0 - p1) * p2 * (1.0 - p2))
        ax2.plot(rho, 100.0 * p_both_miss, label=lbl, color=col, linewidth=2.0)
    ax2.set_xlabel("Failure Correlation rho (Shared Blind Spots)")
    ax2.set_ylabel("Joint Escape Probability (%)")
    ax2.set_title("B. Common-Mode Failure (p_AV = 0.973 fixed)")
    ax2.grid(True, linestyle="--", alpha=0.35)
    ax2.legend(fontsize=8)

    fig.suptitle("Why Reactive AI Cleanup ≠ Prevention & Why Layers Are Not Independent", y=1.02)
    save_fig(fig, "fig3_survival_and_independence")


def plot_gordon_loeb_and_posterior() -> None:
    """Panel A: Gordon-Loeb (2002) optimal spend z*(v). Panel B: Residual risk floor."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.0, 4.2))

    # Panel A: Class I S(z,v) = v^(alpha*z + 1) with normalized loss L = 1, alpha = 4
    v = np.linspace(0.001, 1.0, 300)
    alpha = 4.0
    z_star = []
    for vi in v:
        # Optimal z minimizes z + S(z, vi)*L => derivative = 0 => -alpha*ln(v)*v^(alpha*z+1) = 1
        # S*(v) = 1/(-alpha*ln(v)) => z* = [ln(1/(-alpha*v*ln(v))) / ln(v)] / alpha (clamped >= 0)
        ln_v = math.log(vi)
        inner = -alpha * vi * ln_v
        if inner <= 1.0:
            z_star.append(0.0)
        else:
            z_star.append(-math.log(inner) / (alpha * ln_v))
    z_star = np.array(z_star)
    bound = v / math.e
    ax1.plot(v, z_star, color="#4c78a8", linewidth=2.2, label="Class I optimal spend z*(v)")
    ax1.plot(v, bound, color="#d95f02", linestyle="--", linewidth=1.8, label="Gordon-Loeb bound v/e")
    ax1.set_xlabel("Baseline Vulnerability v (Loss L = 1 normalized)")
    ax1.set_ylabel("Optimal Security Investment z*/L")
    ax1.set_title("A. Gordon-Loeb (2002) Bound (alpha = 4)")
    ax1.grid(True, linestyle="--", alpha=0.35)
    ax1.legend(fontsize=8)

    # Panel B: Bayesian posterior of residual compromise after k clean user-mode scans
    # Host has infection prior pi_0; if infected, fraction c is in observable user-mode (Omega_U)
    # and fraction (1-c) is hidden in kernel/firmware/encrypted blobs (Omega_K).
    # Each scan of Omega_U misses an observable infection with false-negative rate beta.
    k_vals = np.arange(0, 8)
    pi0 = 0.50
    beta = 0.15
    for c, lbl, col in [
        (0.95, "c = 0.95 observable (95% user-mode)", "#1b9e77"),
        (0.80, "c = 0.80 observable (20% hidden/kernel)", "#4c78a8"),
        (0.60, "c = 0.60 observable (40% hidden/opaque)", "#d95f02"),
    ]:
        # Likelihood of k clean scans given infected: c * beta^k + (1 - c)
        lik_h1 = c * (beta**k_vals) + (1.0 - c)
        post = (pi0 * lik_h1) / (pi0 * lik_h1 + (1.0 - pi0) * 1.0)
        floor = (pi0 * (1.0 - c)) / (pi0 * (1.0 - c) + (1.0 - pi0))
        ax2.plot(k_vals, 100.0 * post, "o-", color=col, linewidth=2.0, label=f"{lbl} (floor {100*floor:.1f}%)")
        ax2.axhline(100.0 * floor, color=col, linestyle=":", alpha=0.6)
    ax2.set_xlabel("Number of Clean User-Mode Scans / Checks (k)")
    ax2.set_ylabel("Posterior P(Still Infected | k Clean Checks) (%)")
    ax2.set_title("B. Irreducible Residual Risk Floor (pi_0=0.5, beta=0.15)")
    ax2.set_ylim(0, 56)
    ax2.grid(True, linestyle="--", alpha=0.35)
    ax2.legend(fontsize=7.3, loc="upper right")

    fig.suptitle("Economics of Paid AV vs. Epistemic Limits of 'Upper-Layer' Cleanup", y=1.02)
    save_fig(fig, "fig4_gordon_loeb_and_posterior")


def simulate_markov_strategies(n_sim: int = 100_000, seed: int = 2026) -> dict:
    """
    Illustrative 4-strategy discrete Monte Carlo comparison of single-exposure outcomes.
    Uses AV-Comparatives 2026 empirical block rates where available; other parameters
    (behavioral execution, credential exfil given execution, OS wipe efficacy) are
    explicitly documented scenario assumptions for sensitivity analysis.
    """
    rng = np.random.default_rng(seed)
    strategies = {
        "No AV":              dict(p_block=0.000, p_exfil=0.80, p_upper_clean=0.00, p_wipe=0.00),
        "Defender (Jul-Oct)": dict(p_block=0.973, p_exfil=0.80, p_upper_clean=0.00, p_wipe=0.00),
        "Paid AV (Bitdef.)":  dict(p_block=0.995, p_exfil=0.80, p_upper_clean=0.00, p_wipe=0.00),
        "Defender + AI + Hygiene\n(no wipe)": dict(p_block=0.973, p_exfil=0.80, p_upper_clean=0.80, p_wipe=0.00),
        "Defender + AI + Wipe\n+ 2FA/Token Revoke": dict(p_block=0.973, p_exfil=0.25, p_upper_clean=0.80, p_wipe=0.99),
    }
    results = {}
    for name, cfg in strategies.items():
        # Exposure occurs (conditional on downloading a malicious pirated installer)
        missed = rng.random(n_sim) > cfg["p_block"]
        exfil = missed & (rng.random(n_sim) < cfg["p_exfil"])
        # Among missed: 20% assumed deep/kernel/opaque residual (1-c = 0.20)
        deep = missed & (rng.random(n_sim) < 0.20)
        upper_only = missed & (~deep)
        # Upper-layer cleanup removes upper_only with probability p_upper_clean
        upper_persists = upper_only & (rng.random(n_sim) >= cfg["p_upper_clean"])
        residual = (upper_persists | deep) & (rng.random(n_sim) >= cfg["p_wipe"])
        results[name] = {
            "p_initial_compromise_pct": round(100.0 * missed.mean(), 3),
            "p_credential_theft_pct": round(100.0 * exfil.mean(), 3),
            "p_residual_persistence_pct": round(100.0 * residual.mean(), 3),
        }

    names = list(results.keys())
    x = np.arange(len(names))
    w = 0.26
    fig, ax = plt.subplots(figsize=(10.2, 4.4))
    ax.bar(x - w, [results[n]["p_initial_compromise_pct"] for n in names], width=w, label="Initial Execution", color="#4c78a8")
    ax.bar(x,     [results[n]["p_credential_theft_pct"] for n in names],   width=w, label="Account/Token Theft", color="#d95f02")
    ax.bar(x + w, [results[n]["p_residual_persistence_pct"] for n in names], width=w, label="Residual Host Persistence", color="#1b9e77")
    ax.set_xticks(x)
    ax.set_xticklabels(names, fontsize=8.3)
    ax.set_ylabel("Conditional Outcome Probability (%)")
    ax.set_yscale("log")
    ax.set_ylim(0.01, 130)
    ax.set_title("Monte Carlo Comparison Given One Malicious Installer Execution (N = 100,000; log scale)\n(AV block rates empirical; post-execution params illustrative)")
    ax.grid(axis="y", which="both", linestyle="--", alpha=0.35)
    ax.legend(fontsize=8.5)
    save_fig(fig, "fig5_markov_strategies")
    return results


def main() -> None:
    rows = load_av_data()
    av_stats = plot_av_pareto(rows)
    plot_base_rate_fallacy()
    plot_survival_and_dependence()
    plot_gordon_loeb_and_posterior()
    mc_stats = simulate_markov_strategies()

    summary = {
        "av_comparatives_statistics": av_stats,
        "monte_carlo_conditional_on_exposure": mc_stats,
    }
    (RES_DIR / "summary_stats.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print("DONE. Saved figures to:", FIG_DIR)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
