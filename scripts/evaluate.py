#!/usr/bin/env python
"""Estimate best-of-5 TM-score on the validation set (not computed in the original notebook).

Usage: python scripts/evaluate.py [--data-dir ...]
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import numpy as np  # noqa: E402

from rna3d.config import Config  # noqa: E402
from rna3d.data import load_competition, process_labels  # noqa: E402
from rna3d.metrics import best_of_n  # noqa: E402
from rna3d.predict import predict_rna_structures  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", default=str(Config.data_dir))
    ap.add_argument("--out", default="outputs/validation_scores.json")
    args = ap.parse_args()
    cfg = Config(data_dir=Path(args.data_dir))
    d = load_competition(cfg.data_dir)
    train = process_labels(d["train_labels"])
    ref = process_labels(d["valid_labels"])
    scores = {}
    for row in d["valid_seqs"].itertuples(index=False):
        preds = predict_rna_structures(row.sequence, row.target_id, d["train_seqs"], train,
                                       cfg.n_predictions, getattr(row, "temporal_cutoff", None),
                                       cfg)
        scores[row.target_id] = best_of_n(preds, ref[row.target_id])
        print(row.target_id, f"{scores[row.target_id]:.3f}")
    summary = {"mean_best_of_5_tm": float(np.mean(list(scores.values()))), "per_target": scores}
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(json.dumps(summary, indent=2))
    print("mean best-of-5 TM-score:", round(summary["mean_best_of_5_tm"], 4))


if __name__ == "__main__":
    main()
