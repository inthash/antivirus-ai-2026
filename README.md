# Are Traditional Antiviruses Still Relevant in the 2026 AI Era?

A step-by-step, beginner-to-advanced research paper project investigating whether built-in **Microsoft Defender + an AI agent** (such as Antigravity or Claude) is enough against modern malware and infostealers — motivated by a real October–December 2026 PC incident.

## Repository Structure

```text
av_relevance_2026/
├── README.md                          # Project overview and local run guide
├── SOURCES.md                         # Complete transparent list of every source, URL, DOI, and caveat
├── .gitignore                         # Ignores LaTeX temp/build files and Python caches
├── data/
│   ├── av_comparatives_2026.csv       # Partial AV-Comparatives 2026 real-world test data (n=400)
│   └── threat_and_llm_metrics.csv     # Threat report, dataset, LLM IR, and case-study metrics
├── src/
│   └── models_and_plots.py            # Python script generating stats and all 5 figures
├── results/
│   └── summary_stats.json             # Output from models_and_plots.py (Wilson CIs, Fisher tests, Monte Carlo)
└── paper/
    ├── main.tex                       # Progressive LaTeX draft (basics first; advanced models in Appendix)
    ├── references.bib                 # Verified BibTeX bibliography
    └── figures/                       # Vector PDF and 300 DPI PNG plots
```

## How to Run Locally (VS Code + MiKTeX + Python)

1. **Open in VS Code:** Open `d:\New` (which already contains `.vscode/settings.json` configured for **LaTeX Workshop** with `autoBuild.run: "onSave"` and output folder `%DIR%/build`).
2. **Edit & Compile LaTeX:** Open `paper/main.tex` and press **Ctrl+S** to auto-compile, or run manually from `paper/`:
   ```powershell
   pdflatex -output-directory=build main.tex
   bibtex build/main
   pdflatex -output-directory=build main.tex
   pdflatex -output-directory=build main.tex
   ```
3. **Regenerate Python Statistics & Plots:**
   ```powershell
   python src\models_and_plots.py   # or your Anaconda python.exe path
   ```

## Step-by-Step Roadmap
- [x] **Stage 0:** Document the Oct 29 – Dec 24, 2026 incident & Conflict of Interest preface
- [x] **Stage 1:** Build plain-English basics (AV vs. Defender vs. infostealers vs. AI agents)
- [x] **Stage 2:** Catalog initial datasets, papers, and verified sources (`SOURCES.md`)
- [x] **Stage 3:** Create private GitHub repository and store all code/data/LaTeX
- [ ] **Stage 4:** Add remaining 11 AV-Comparatives vendor rows + AV-TEST 2025–2026 tables from official PDFs
- [ ] **Stage 5:** Verify exact edition years/author lists for Verizon DBIR, IBM X-Force, and NDSS 2026 *Agent-Lock*
- [ ] **Stage 6:** Move step-by-step from Level 1 (percentages) to Level 5 (advanced probabilistic & game-theoretic models)
