"""Figures from the notebook (with NaN-safe statistics)."""
from __future__ import annotations

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

from .config import BASES  # noqa: E402

BASE_COLORS = {"A": "red", "C": "blue", "G": "green", "U": "orange"}


def plot_base_composition(comps: dict, path=None):
    """``comps`` = {"Train": {...}, "Validation": {...}, ...} from ``data.base_composition``."""
    fig, ax = plt.subplots(figsize=(10, 6))
    x, w = np.arange(4), 0.8 / len(comps)
    for k, (name, comp) in enumerate(comps.items()):
        ax.bar(x + (k - (len(comps) - 1) / 2) * w, [comp[b] for b in BASES], w, label=name)
    ax.set_xticks(x, list(BASES))
    ax.set_ylabel("Percentage (%)")
    ax.set_title("Nucleotide Composition Across Datasets")
    ax.legend()
    ax.grid(alpha=0.3, axis="y")
    fig.tight_layout()
    if path:
        fig.savefig(path, dpi=120)
    return fig


def plot_distance_histograms(sequential, pairwise, path=None):
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    panels = [(axes[0], sequential, "Sequential C1' distance", "steelblue"),
              (axes[1], pairwise, "Non-sequential pairwise distance", "coral")]
    for ax, vals, title, color in panels:
        vals = np.asarray(vals, float)
        vals = vals[~np.isnan(vals)]
        ax.hist(vals, bins=50, color=color, edgecolor="black", alpha=0.7)
        ax.axvline(np.mean(vals), color="red", ls="--", label=f"Mean: {np.mean(vals):.2f} Å")
        ax.set_xlabel("Distance (Å)")
        ax.set_title(title)
        ax.legend()
        ax.grid(alpha=0.3)
    fig.tight_layout()
    if path:
        fig.savefig(path, dpi=120)
    return fig


def plot_predictions(target_id, sequence, predictions, path=None):
    fig = plt.figure(figsize=(15, 10))
    for k, coords in enumerate(predictions[:5]):
        ax = fig.add_subplot(2, 3, k + 1, projection="3d")
        ax.plot(*coords.T, "b-", alpha=0.6, lw=1.5)
        ax.scatter(*coords.T, c=[BASE_COLORS.get(b, "gray") for b in sequence], s=30)
        ax.set_title(f"Prediction {k + 1}")
    fig.suptitle(f"5 structure predictions for {target_id} ({len(sequence)} nt)")
    fig.tight_layout()
    if path:
        fig.savefig(path, dpi=110)
    return fig
