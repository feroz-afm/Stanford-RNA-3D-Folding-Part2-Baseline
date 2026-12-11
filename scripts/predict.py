#!/usr/bin/env python
"""Generate submission.csv (5 C1' models per test target), as in the notebook.

Usage: python scripts/predict.py [--data-dir DIR] [--split test|valid] [--plot 2]
"""
import argparse
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from rna3d.config import Config  # noqa: E402
from rna3d.data import load_competition, process_labels  # noqa: E402
from rna3d.plots import plot_predictions  # noqa: E402
from rna3d.predict import build_submission, predict_rna_structures, submission_rows  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", default=str(Config.data_dir))
    ap.add_argument("--split", choices=["test", "valid"], default="test")
    ap.add_argument("--out", default="outputs/submission.csv")
    ap.add_argument("--plot", type=int, default=2, help="plot the first N targets")
    args = ap.parse_args()
    cfg = Config(data_dir=Path(args.data_dir))
    d = load_competition(cfg.data_dir)
    coords = process_labels(d["train_labels"])
    seqs = d["test_seqs"] if args.split == "test" else d["valid_seqs"]

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    rows, start = [], time.time()
    for k, row in enumerate(seqs.itertuples(index=False)):
        cutoff = getattr(row, "temporal_cutoff", None)
        preds = predict_rna_structures(row.sequence, row.target_id, d["train_seqs"], coords,
                                       cfg.n_predictions, cutoff, cfg)
        rows += submission_rows(row.target_id, row.sequence, preds)
        if k < args.plot:
            plot_predictions(row.target_id, row.sequence, preds,
                             out.parent / f"predictions_{row.target_id}.png")
        print(f"[{k + 1}/{len(seqs)}] {row.target_id} ({len(row.sequence)} nt) "
              f"{time.time() - start:.0f}s")
    build_submission(rows).to_csv(out, index=False)
    print("saved", out)


if __name__ == "__main__":
    main()
