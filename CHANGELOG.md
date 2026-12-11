# Changelog

## [1.0.0] - 2026-12-12
### Added
- `rna3d` package: data loading, template search, template adaptation, de novo folding, geometric refinement, submission writer, approximate TM-score, plots.
- Scripts: data download, EDA, prediction (`submission.csv`), validation scoring.
- Recorded figures in `results/`, tests, CI, Makefile and documentation.

### Changed
- Notebook moved to `notebooks/`.
- README rewritten: the method is template-based modelling, **not** a PyTorch deep-learning model as the old README said.

### Fixed (in the package, notebook unchanged)
- NaN-safe distance statistics (the notebook plot shows `Mean: nan`).
- Deterministic seeds (`zlib.crc32` instead of Python's randomised `hash`).
- `PairwiseAligner` instead of the deprecated `pairwise2`.

## [0.1.0] - 2026-01-22
- Initial notebook upload.
