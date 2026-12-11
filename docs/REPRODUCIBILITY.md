# Reproducing

```bash
git clone https://github.com/feroz-afm/Stanford-RNA-3D-Folding-Part2-Baseline
cd Stanford-RNA-3D-Folding-Part2-Baseline
pip install -r requirements.txt
make data        # Kaggle CLI + accepted competition rules
make eda         # outputs/base_composition.png, outputs/distance_distributions.png
make predict     # outputs/submission.csv (+ 3D plots of the first 2 targets)
make evaluate    # outputs/validation_scores.json (approx. best-of-5 TM-score)
```

- CPU only, no GPU needed. Expect ~1–1.5 h for the full test set.
- `scripts/predict.py --split valid` predicts the validation targets instead.
- The package is a cleaned re-implementation. Coordinates will not match the notebook's `submission.csv` exactly, because of the different RNG and the gap-filling details (see [LIMITATIONS.md](LIMITATIONS.md) §4).
- To re-run the original on Kaggle, open [`notebooks/stanford-rna-3d-folding-part2-baseline.ipynb`](../notebooks/stanford-rna-3d-folding-part2-baseline.ipynb) and attach the competition data.
