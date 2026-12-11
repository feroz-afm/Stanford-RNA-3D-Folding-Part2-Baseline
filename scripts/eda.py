#!/usr/bin/env python
"""Re-create the EDA figures: base composition and C1' distance distributions."""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np  # noqa: E402

from rna3d.config import Config  # noqa: E402
from rna3d.data import (base_composition, load_competition, process_labels,  # noqa: E402
                        sequential_distances)
from rna3d.plots import plot_base_composition, plot_distance_histograms  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", default=str(Config.data_dir))
    ap.add_argument("--sample", type=int, default=100)
    args = ap.parse_args()
    d = load_competition(args.data_dir)
    out = Path("outputs")
    out.mkdir(exist_ok=True)
    plot_base_composition({
        "Train": base_composition(d["train_seqs"]["sequence"]),
        "Validation": base_composition(d["valid_seqs"]["sequence"]),
        "Test": base_composition(d["test_seqs"]["sequence"]),
    }, out / "base_composition.png")

    rng = np.random.default_rng(42)
    coords = process_labels(d["train_labels"])
    ids = rng.choice(list(coords), size=min(args.sample, len(coords)), replace=False)
    seq_d, pair_d = [], []
    for tid in ids:
        c = coords[tid]
        seq_d += sequential_distances(c).tolist()
        idx = np.sort(rng.choice(len(c), size=min(20, len(c)), replace=False))
        for a in range(len(idx)):
            for b in range(a + 2, len(idx)):
                pair_d.append(np.linalg.norm(c[idx[a]] - c[idx[b]]))
    plot_distance_histograms(seq_d, pair_d, out / "distance_distributions.png")
    print("saved figures to", out)


if __name__ == "__main__":
    main()
