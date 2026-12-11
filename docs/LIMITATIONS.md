# Limitations & Honest Notes

1. **Not deep learning.** The original README described a "PyTorch-based deep learning pipeline". The notebook actually contains no neural network. It is template-based modelling with heuristics, and the README has been corrected.
2. **No evaluation score.** TM-score is never computed, so there is no validation number in the notebook. `scripts/evaluate.py` adds an approximate estimate. The official metric uses US-align, so numbers can differ slightly.
3. **`Mean: nan` in the distance plot.** Missing label coordinates are not removed before averaging.
4. **Not reproducible as written.** Template noise uses the unseeded global NumPy RNG, and de novo seeds use Python's `hash()`, which changes between interpreter runs. The package uses `zlib.crc32` and a seeded generator instead.
5. **Similarity normalisation.** Dividing by `2 × min(len)` favours short templates and can exceed 1 in edge cases. Sequence identity or coverage-aware scores may rank templates better.
6. **Single reference structure.** Only `x_1, y_1, z_1` of each training target is used, even when alternative structures exist.
7. **Heuristic geometry.** The distance windows (5.5–6.5 Å, 3.8 Å, 10.5 Å) are rough C1′ statistics. Base pairing is guessed only from sequence complementarity within 20 nt, with no secondary-structure prediction.
8. **Slow.** Pure-Python `pairwise2` (deprecated in Biopython) over all training sequences takes ~88 min. The package uses `PairwiseAligner`. Pre-filtering with k-mers or MMseqs2 would be much faster.
9. **Validation and test appear identical** (same composition), so validation is not an independent check for the hidden test set.
