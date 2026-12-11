# Methodology

> **Note:** despite the old README, this is **not** a neural network and uses no PyTorch. It is a **template-based modelling (TBM)** pipeline with a de novo fallback.

```
query sequence ─▶ global alignment vs 5,716 training RNAs (released before temporal_cutoff)
                     │
          top-5 templates (similarity = score / (2·min length))
                     │
     ┌───────────────┴───────────────┐
     ▼                               ▼
 map template C1′ coords        (not enough templates)
 onto aligned positions               │
 fill gaps (interp. / 4 Å steps)      ▼
     │                         de novo fold (helix start + random
     ▼                         chain biased toward complementary bases)
 confidence-aware refinement          │
 + Gaussian noise (σ = max(0.05, 0.8 − sim))   refinement (confidence 0.2)
     └───────────────┬───────────────┘
                     ▼
            5 models → submission.csv
```

## 1. Template search (`rna3d.templates`)
- Global alignment (match +2, mismatch −1, gap open −10, gap extend −0.5).
- Templates whose length differs by more than 50 % are skipped.
- Templates released after the target's `temporal_cutoff` are excluded.
- Similarity is the alignment score divided by the maximum possible score of the shorter sequence. The top 5 are kept.

## 2. Template adaptation (`rna3d.geometry.map_alignment`, `fill_gaps`)
- Aligned residue pairs copy the template's C1′ coordinates.
- Query residues opposite a gap are filled by **linear interpolation** between neighbours, or **extended in 4 Å steps** at the chain ends.

## 3. Geometric refinement (`rna3d.geometry.refine`)
Strength = `0.8 × (1 − min(similarity, 0.8))`, so a good template is barely changed:
1. **Backbone step**: consecutive C1′ distances outside 5.5–6.5 Å are pulled toward 6.0 Å.
2. **Clash removal**: non-consecutive residues closer than 3.8 Å are pushed apart.
3. **Light base pairing** (only when strength > 0.3): complementary bases 3–20 positions apart and 8–14 Å away are nudged toward 10.5 Å.

## 4. Ensemble diversity
Template models get Gaussian noise that is smaller for better templates. If fewer than 5 templates exist, **de novo** structures fill the remaining slots.

## 5. De novo fold (`rna3d.geometry.generate_rna_structure`)
It starts with 3 helical residues, then walks in 3.5–4.5 Å steps with random turns. With 70 % probability it places a residue ~10 Å from an earlier complementary base, which roughly imitates hairpins.

## Notebook → package

| Notebook function | Package |
|---|---|
| `process_labels` | `rna3d.data.process_labels` (vectorised groupby) |
| `find_similar_sequences` | `rna3d.templates.find_similar_sequences` |
| `adapt_template_to_query` | `rna3d.geometry.map_alignment` + `fill_gaps` |
| `adaptive_rna_constraints` | `rna3d.geometry.refine` |
| `generate_basic_structure` / `generate_rna_structure` | `rna3d.geometry.basic_helix` / `generate_rna_structure` |
| `predict_rna_structures` | `rna3d.predict.predict_rna_structures` |
| submission loop | `scripts/predict.py` |
| *(none)* | `rna3d.metrics.tm_score`, `scripts/evaluate.py` |
