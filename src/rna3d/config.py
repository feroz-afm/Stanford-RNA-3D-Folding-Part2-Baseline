"""Constants used by the notebook pipeline."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

BASES = "ACGU"
PAIRS = {"A": "U", "U": "A", "G": "C", "C": "G"}


@dataclass
class Config:
    data_dir: Path = Path("data/stanford-rna-3d-folding-2")
    output_dir: Path = Path("outputs")
    n_predictions: int = 5
    # global alignment scores (Biopython globalms: match, mismatch, gap open, gap extend)
    match: float = 2.0
    mismatch: float = -1.0
    gap_open: float = -10.0
    gap_extend: float = -0.5
    max_length_diff: float = 0.5  # skip templates whose length differs by more than 50 %
    # geometry (C1' atoms, Angstrom)
    seq_min_dist: float = 5.5
    seq_max_dist: float = 6.5
    clash_dist: float = 3.8
    pair_dist: float = 10.5
    seed: int = 42
