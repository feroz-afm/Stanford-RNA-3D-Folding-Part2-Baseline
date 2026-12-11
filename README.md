<p align="center"><img src="assets/banner.svg" alt="RNA 3D Structure Prediction" width="100%"></p>

<h1 align="center">Stanford RNA 3D Folding Part 2: Template-Based Baseline</h1>

<p align="center"><b>Predicting RNA 3D structure (C1′ coordinates) from sequence alone, using template search, geometric refinement and a 5-model ensemble</b></p>

<p align="center">
  <a href="https://github.com/feroz-afm/Stanford-RNA-3D-Folding-Part2-Baseline/actions/workflows/ci.yml"><img src="https://github.com/feroz-afm/Stanford-RNA-3D-Folding-Part2-Baseline/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Biopython-alignment-2e7d32" alt="Biopython">
  <a href="https://www.kaggle.com/code/mdferozahmedafm/stanford-rna-3d-folding-part2-baseline"><img src="https://img.shields.io/badge/Kaggle-Notebook-20BEFF?logo=kaggle&logoColor=white" alt="Kaggle"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-yellow" alt="MIT"></a>
</p>

## 📌 Overview

RNA molecules do their jobs (catalysis, gene regulation, viral replication) through the **3D shapes** they fold into. The **Stanford RNA 3D Folding Part 2** Kaggle challenge asks: given only a nucleotide sequence, predict the x, y, z position of every residue's **C1′ atom**, as **five candidate models**, scored by best-of-5 **TM-score**.

This repository is a complete, explainable **baseline** for that task:

1. **Find templates**: globally align the query against 5,716 training RNAs with known structures, respecting the temporal cutoff.
2. **Transfer coordinates**: copy the template's C1′ positions onto aligned residues, then interpolate or extend the gaps.
3. **Refine**: confidence-aware constraints for backbone step length, steric clashes and light base pairing.
4. **Fill the ensemble**: when fewer than 5 templates exist, add physically plausible **de novo** folds.
5. **Submit**: write a ready-to-upload `submission.csv` with 5 models per target.

The original Kaggle notebook is now a tested Python package (`src/rna3d`) with scripts for EDA, prediction and validation scoring.

## 💡 Why This Project

- **Biology & medicine**: RNA structure underpins RNA therapeutics, mRNA vaccine design, antiviral targets and synthetic biology.
- **An open problem**: unlike proteins, RNA has few solved structures, and deep learning still struggles, so strong *baselines* matter.
- **A reference to beat**: a valid end-to-end pipeline and a clear method make it easy to measure whether a fancier model actually helps.
- **Learning**: hands-on practice with sequence alignment, 3D geometry, ensembles and structure metrics.

More: [`docs/MOTIVATION.md`](docs/MOTIVATION.md) · [`docs/COMPETITION.md`](docs/COMPETITION.md)

## 🔬 Method

```
sequence ─▶ align vs 5,716 training RNAs (before temporal_cutoff) ─▶ top-5 templates
        ─▶ copy C1′ coords + fill gaps ─▶ confidence-aware refinement + noise ─┐
        ─▶ (if < 5 templates) de novo fold ─▶ refinement ─────────────────────┴─▶ 5 models ─▶ submission.csv
```

| Component | Details |
|---|---|
| Alignment | Global (Needleman–Wunsch style): match +2, mismatch −1, gap −10 / −0.5; length difference ≤ 50 % |
| Similarity | score / (2 × shorter length) |
| Refinement strength | `0.8 × (1 − min(similarity, 0.8))`, so good templates are barely changed |
| Constraints | C1′ step 5.5–6.5 Å · clash < 3.8 Å · base-pair C1′ ≈ 10.5 Å |
| Ensemble noise | σ = max(0.05, 0.8 − similarity) Å |
| De novo fallback | helical start + 3.5–4.5 Å random walk biased toward complementary bases |

> ℹ️ This is **template-based modelling, not a neural network**. An earlier version of this README wrongly called it a PyTorch deep-learning pipeline.

Details: [`docs/METHODOLOGY.md`](docs/METHODOLOGY.md)
