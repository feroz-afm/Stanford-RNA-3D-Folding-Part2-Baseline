# Results

## What the notebook produced
| Output | Value |
|---|---|
| Targets predicted | 28 test RNAs |
| Models per target | 5 |
| Submission | `submission.csv` (`ID, resname, resid, x_1 … z_5`) |
| Runtime on Kaggle | **5,282 s (~88 min)** |
| Mean / median template similarity | **0.182 / 0.108** |

> **No TM-score was computed in the notebook.** The quality of the submission is unknown from this repository alone. Use `make evaluate` to score the validation set with the approximate TM-score in `rna3d.metrics`, or check the Kaggle leaderboard entry of the notebook.

## Template similarity
![Template similarity](../results/figures/template_similarity.png)

This histogram has 140 scores: 28 targets × top 5 templates. The plot title says "50" because `n_samples=50` was requested, but only 28 test sequences exist.
- **Most templates are weak.** The median similarity is 0.108, and about 70 % of scores are below 0.2.
- A small group of **5 scores near 0.92** most likely belongs to one target with several near-identical templates. Here template copying should work well.
- For weak templates, refinement is strongest and noise is largest (σ up to about 0.75 Å). The models are then closer to de novo guesses.

## Example ensembles
| 8ZNQ (30 nt) | 9IWF (69 nt) |
|:---:|:---:|
| ![8ZNQ](../results/figures/predictions_8ZNQ.png) | ![9IWF](../results/figures/predictions_9IWF.png) |

The 5 models of one target differ a lot. They come from different templates and therefore sit in different coordinate frames (some around x ≈ 150–200 Å). This does not matter for TM-score, which superposes before scoring. The diversity is intended, because only the best of the 5 counts.

## Interpretation
- The pipeline is **fast to understand and fully valid**: every residue gets coordinates, there are no NaNs, and the format is correct.
- Its accuracy is limited by **template availability**. With a median similarity of ~0.1, most targets have no close homolog among the 5.7k training RNAs.
- The runtime is dominated by **~160,000 Python alignments** (28 queries × 5,716 templates). This is why the first progress line shows 2,588 s: the similarity plot alone ran a full search for every target.
