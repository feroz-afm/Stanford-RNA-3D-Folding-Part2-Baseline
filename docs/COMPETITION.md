# The Competition

**Stanford RNA 3D Folding Part 2** (Kaggle, `stanford-rna-3d-folding-2`).

| Item | Details |
|---|---|
| Input | RNA sequence (A, C, G, U), plus metadata such as `temporal_cutoff` |
| Output | x, y, z of the **C1′ atom** of every nucleotide, **5 models** per target (`x_1 … z_5`) |
| Metric | **TM-score**. The best of the 5 models counts for each target, averaged over targets. |
| Submission | `submission.csv` with columns `ID, resname, resid, x_1, y_1, z_1, …, x_5, y_5, z_5` |

### TM-score in one paragraph
TM-score compares a predicted structure with the reference after the best superposition. Each residue contributes `1 / (1 + (d/d0)^2)`, where `d` is its distance after superposition and `d0` grows with RNA length. The score is between 0 and 1. Scores above ~0.45 usually mean the global fold is right. It is invariant to rotation and translation, which is why the absolute coordinates in a submission do not matter. A local approximation is implemented in [`src/rna3d/metrics.py`](../src/rna3d/metrics.py).

### Temporal cutoff
Every target has a `temporal_cutoff` date. A template may only be used if it was released **before** that date, otherwise the prediction would "know the future". This baseline respects it.
