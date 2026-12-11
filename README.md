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

## 📊 Results

| Output | Value |
|---|---|
| Test targets predicted | **28**, × 5 models each |
| Training templates searched | 5,716 |
| Mean / median template similarity | **0.182 / 0.108** |
| Runtime (Kaggle CPU) | ~88 min |
| Submission | valid `submission.csv`, no missing coordinates |

<table>
<tr>
<td width="50%"><img src="results/figures/template_similarity.png" alt="Template similarity"><p align="center"><sub>Template similarity of the top-5 hits per test target</sub></p></td>
<td width="50%"><img src="results/figures/base_composition.png" alt="Base composition"><p align="center"><sub>Nucleotide composition: train is G-rich</sub></p></td>
</tr>
<tr>
<td colspan="2"><img src="results/figures/predictions_9IWF.png" alt="Predicted ensemble for 9IWF"><p align="center"><sub>Five predicted C1′ models for target 9IWF (69 nt)</sub></p></td>
</tr>
</table>

**Key findings**
- **Templates are usually weak**: the median similarity is ~0.11, so most targets have no close homolog, and the models lean on refinement and de novo folds.
- A few targets have **near-identical templates (~0.92)**, where coordinate transfer should be accurate.
- Consecutive C1′ distances cluster at **~6 Å**, which justifies the backbone constraint.
- ⚠️ The notebook **did not compute a TM-score**. `make evaluate` adds an approximate best-of-5 TM-score on the validation set.

Full analysis: [`docs/RESULTS.md`](docs/RESULTS.md)

## 🗂️ Dataset

| File | Content |
|---|---|
| `train_sequences.csv` / `train_labels.csv` | 5,716 RNAs with C1′ coordinates |
| `validation_*` | 28 targets with reference structures |
| `test_sequences.csv` | 28 targets to predict |

Source: [Kaggle competition data](https://www.kaggle.com/competitions/stanford-rna-3d-folding-2/data). See [`docs/DATASET.md`](docs/DATASET.md).

## 📁 Project Structure

```
Stanford-RNA-3D-Folding-Part2-Baseline/
├── notebooks/          # original Kaggle notebook with outputs
├── src/rna3d/          # reusable package
│   ├── data.py         #   load CSVs, labels → coordinate arrays, composition
│   ├── templates.py    #   global alignment + temporal-cutoff template search
│   ├── geometry.py     #   coordinate transfer, gap filling, refinement, de novo fold
│   ├── predict.py      #   5-model ensemble + submission writer
│   ├── metrics.py      #   Kabsch superposition + approximate TM-score
│   └── plots.py        #   EDA and 3D ensemble figures
├── scripts/            # download_data.sh · eda.py · predict.py · evaluate.py
├── configs/            # default.yaml (all constants used)
├── results/figures/    # figures from the notebook run
├── docs/               # motivation, competition, dataset, method, results, limitations, …
├── tests/              # 19 unit tests
└── data/               # competition CSVs go here (not committed)
```

## 🚀 Quick Start

```bash
git clone https://github.com/feroz-afm/Stanford-RNA-3D-Folding-Part2-Baseline
cd Stanford-RNA-3D-Folding-Part2-Baseline
pip install -r requirements.txt
make data       # download competition data (Kaggle CLI)
make eda        # composition + distance plots
make predict    # outputs/submission.csv
make evaluate   # approximate best-of-5 TM-score on validation
```

```python
from rna3d.data import load_competition, process_labels
from rna3d.predict import predict_rna_structures

d = load_competition("data/stanford-rna-3d-folding-2")
coords = process_labels(d["train_labels"])
models = predict_rna_structures("GGGAAACCCUUU", "demo", d["train_seqs"], coords)
print(len(models), models[0].shape)   # 5 (12, 3)
```

Or open the [notebook on Kaggle](https://www.kaggle.com/code/mdferozahmedafm/stanford-rna-3d-folding-part2-baseline).

## 🧪 Testing

```bash
pip install -r requirements-dev.txt
make test   # data, alignment, gap filling, refinement, de novo, submission format, TM-score, plots
```

## ⚠️ Limitations

- There is no TM-score in the original notebook, so its accuracy is not measured here.
- Results are not reproducible as written (unseeded noise, Python `hash()` seeds). The package fixes both.
- The distance plot shows `Mean: nan` because missing coordinates are not dropped.
- Geometry rules are heuristic, base pairing is guessed from complementarity only, and only one reference structure per training RNA is used.
- It is slow (~88 min), because every query is aligned against every template in pure Python.

Details: [`docs/LIMITATIONS.md`](docs/LIMITATIONS.md)

## 🛣️ Future Work

- [ ] Faster template search (k-mer prefilter, MMseqs2 / Infernal)
- [ ] Secondary-structure-aware folding (ViennaRNA, EternaFold) to place helices correctly
- [ ] Learned models: RhoFold+, trRosettaRNA-style distance prediction, or an AlphaFold 3 baseline
- [ ] Smarter ensemble selection (cluster models, rank by predicted quality)
- [ ] Report official US-align TM-scores on validation

## 📚 Related Work

- **Template / fragment modelling**: ModeRNA (Rother et al., 2011) · RNAComposer (Popenda et al., 2012) · FARFAR2 (Watkins et al., 2020)
- **Deep learning**: trRosettaRNA (Wang et al., 2023) · RhoFold+ (Shen et al., 2024) · AlphaFold 3 (Abramson et al., 2024) · CASP15 RNA assessment (Das et al., 2023)
- **Tools & metrics**: Needleman–Wunsch (1970) · Biopython (Cock et al., 2009) · Kabsch (1976) · TM-score (Zhang & Skolnick, 2004) · US-align (Zhang et al., 2022)

Full list: [`docs/RELATED_WORK.md`](docs/RELATED_WORK.md)

## 👨‍💻 Author

**Md Feroz Ahmed**, AI Engineer & Researcher · CSE, Pundra University of Science & Technology

🌐 [Portfolio](https://feroz-portfolio-h82y.vercel.app/) · ✉️ [ferozahmedafm@gmail.com](mailto:ferozahmedafm@gmail.com) · 💼 [LinkedIn](https://www.linkedin.com/in/md-feroz-ahmed-8126b53aa/) · 📊 [Kaggle](https://www.kaggle.com/mdferozahmedafm) · 🐙 [GitHub](https://github.com/feroz-afm)

## 📝 Citation

```bibtex
@software{ahmed2026rna3dbaseline,
  author = {Ahmed, Md Feroz},
  title  = {Stanford RNA 3D Folding Part 2: Template-Based Baseline},
  year   = {2026},
  url    = {https://github.com/feroz-afm/Stanford-RNA-3D-Folding-Part2-Baseline}
}
```

## 📄 License

[MIT](LICENSE). Competition data belongs to the organizers and follows Kaggle's competition rules.

<p align="center"><sub>⭐ Star the repo if it helps your RNA folding work!</sub></p>
