"""Loading competition files and turning label rows into coordinate arrays."""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from .config import BASES

FILES = {
    "train_seqs": "train_sequences.csv",
    "valid_seqs": "validation_sequences.csv",
    "test_seqs": "test_sequences.csv",
    "train_labels": "train_labels.csv",
    "valid_labels": "validation_labels.csv",
}


def load_competition(data_dir) -> dict:
    """Read the five competition CSV files into a dict of DataFrames."""
    data_dir = Path(data_dir)
    return {key: pd.read_csv(data_dir / name) for key, name in FILES.items()}


def target_id(residue_id: str) -> str:
    """``'8ZNQ_12'`` -> ``'8ZNQ'`` (target ids may themselves contain underscores)."""
    return residue_id.rsplit("_", 1)[0]


def process_labels(labels: pd.DataFrame, structure: int = 1) -> dict:
    """Map each target id to an ``(L, 3)`` array of C1' coordinates of one reference structure."""
    cols = [f"x_{structure}", f"y_{structure}", f"z_{structure}"]
    df = labels.assign(_target=labels["ID"].map(target_id))
    return {
        tid: group.sort_values("resid")[cols].to_numpy(dtype=float)
        for tid, group in df.groupby("_target", sort=False)
    }


def base_composition(sequences) -> dict:
    """Percentage of A, C, G and U over all sequences (other characters are ignored)."""
    counts = dict.fromkeys(BASES, 0)
    for seq in sequences:
        for base in seq:
            if base in counts:
                counts[base] += 1
    total = sum(counts.values()) or 1
    return {b: 100 * c / total for b, c in counts.items()}


def sequential_distances(coords: np.ndarray) -> np.ndarray:
    """Distances between consecutive residues, NaN pairs removed."""
    d = np.linalg.norm(np.diff(coords, axis=0), axis=1)
    return d[~np.isnan(d)]
