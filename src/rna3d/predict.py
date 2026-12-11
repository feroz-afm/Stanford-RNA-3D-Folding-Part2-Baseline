"""Hybrid predictor: up to 5 template-based models, topped up with de novo folds."""
from __future__ import annotations

import zlib

import numpy as np
import pandas as pd

from .config import Config
from .geometry import fill_gaps, generate_rna_structure, map_alignment, refine
from .templates import align, find_similar_sequences


def stable_seed(target_id: str, k: int) -> int:
    """Deterministic seed (the notebook used Python ``hash``, which changes every run)."""
    return zlib.crc32(target_id.encode()) % 10000 + k * 1000


def predict_rna_structures(sequence, target_id, train_seqs, coords_dict, n_predictions=5,
                           temporal_cutoff=None, cfg: Config | None = None):
    cfg = cfg or Config()
    rng = np.random.default_rng(stable_seed(target_id, 0) + cfg.seed)
    preds = []
    hits = find_similar_sequences(sequence, train_seqs, coords_dict, temporal_cutoff,
                                  n_predictions, cfg)
    for _, tseq, sim, tcoords in hits:
        aq, at, _ = align(sequence, tseq, cfg)
        coords = fill_gaps(map_alignment(aq, at, tcoords), rng)
        coords = refine(coords, sequence, confidence=sim, cfg=cfg)
        coords = coords + rng.normal(0, max(0.05, 0.8 - sim), coords.shape)
        preds.append(coords)
    while len(preds) < n_predictions:
        coords = generate_rna_structure(sequence, seed=stable_seed(target_id, len(preds)))
        preds.append(refine(coords, sequence, confidence=0.2, cfg=cfg))
    return preds[:n_predictions]


def submission_rows(target_id: str, sequence: str, predictions) -> list[dict]:
    rows = []
    for j, base in enumerate(sequence):
        row = {"ID": f"{target_id}_{j + 1}", "resname": base, "resid": j + 1}
        for k, p in enumerate(predictions, 1):
            row[f"x_{k}"], row[f"y_{k}"], row[f"z_{k}"] = (float(v) for v in p[j])
        rows.append(row)
    return rows


def submission_columns(n_predictions: int = 5) -> list[str]:
    cols = ["ID", "resname", "resid"]
    for k in range(1, n_predictions + 1):
        cols += [f"x_{k}", f"y_{k}", f"z_{k}"]
    return cols


def build_submission(rows) -> pd.DataFrame:
    return pd.DataFrame(rows)[submission_columns()]
