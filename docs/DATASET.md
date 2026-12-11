# Dataset

| File | Rows / targets (from the notebook) |
|---|---|
| `train_sequences.csv` | **5,716** training sequences |
| `train_labels.csv` | C1′ coordinates for all 5,716 training targets |
| `validation_sequences.csv` + labels | **28** targets |
| `test_sequences.csv` | **28** targets |

Labels have one row per residue (`ID = <target_id>_<resid>`). `process_labels` groups them by target and uses the **first reference structure** (`x_1, y_1, z_1`).

## Nucleotide composition
![Base composition](../results/figures/base_composition.png)

The training set is **G-rich (~31 % G)**. That is typical for structured RNAs with many G-C pairs. Validation and test have more A and U. Their bars are identical, which suggests the 28 validation and 28 test sequences are the same set of targets.

## C1′ distances
![Distance distributions](../results/figures/distance_distributions.png)

- **Consecutive residues** cluster tightly around ~6 Å. This is the C1′–C1′ step that motivates the 5.5–6.5 Å constraint.
- **Non-consecutive distances** peak at 10–30 Å with a long tail past 200 Å for large RNAs.
- The legend says `Mean: nan` because some label rows have **missing coordinates** (unresolved residues), and `np.mean` propagates NaN. The package version (`rna3d.data.sequential_distances`, `rna3d.plots`) drops NaNs first.
