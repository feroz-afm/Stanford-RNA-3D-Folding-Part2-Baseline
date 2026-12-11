# Data

Competition files are not committed. Run `make data` (Kaggle CLI, rules accepted) or download them from
[Stanford RNA 3D Folding Part 2](https://www.kaggle.com/competitions/stanford-rna-3d-folding-2) into `data/stanford-rna-3d-folding-2/`:

| File | Content |
|---|---|
| `train_sequences.csv` | `target_id`, `sequence`, `temporal_cutoff`, … (5,716 targets) |
| `train_labels.csv` | one row per residue: `ID` (`<target>_<resid>`), `resname`, `resid`, `x_1, y_1, z_1` (C1′ atom) |
| `validation_sequences.csv` / `validation_labels.csv` | 28 targets with reference structures |
| `test_sequences.csv` | 28 targets to predict |
