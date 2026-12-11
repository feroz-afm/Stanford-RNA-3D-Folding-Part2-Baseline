"""Template adaptation, de novo generation and geometric refinement."""
from __future__ import annotations

import numpy as np

from .config import PAIRS, Config

TYPICAL_STEP = 4.0  # Angstrom, used to extend unmapped ends


def map_alignment(aligned_query: str, aligned_template: str, template_coords) -> np.ndarray:
    """Copy template coordinates onto aligned query positions; unmapped positions are NaN."""
    n_query = len(aligned_query.replace("-", ""))
    out = np.full((n_query, 3), np.nan)
    qi = ti = 0
    for q, t in zip(aligned_query, aligned_template):
        if q != "-" and t != "-":
            if ti < len(template_coords):
                out[qi] = template_coords[ti]
            qi += 1
            ti += 1
        elif q != "-":
            qi += 1
        elif t != "-":
            ti += 1
    return out


def fill_gaps(coords: np.ndarray, rng: np.random.Generator | None = None) -> np.ndarray:
    """Fill NaN rows: linear interpolation inside, straight or random 4 Å steps at the ends."""
    rng = rng or np.random.default_rng()
    c = np.array(coords, dtype=float)
    valid = ~np.isnan(c[:, 0])
    if not valid.any():
        return basic_helix(len(c))
    idx = np.flatnonzero(valid)
    for i in range(len(c)):
        if valid[i]:
            continue
        prev, nxt = idx[idx < i], idx[idx > i]
        if len(prev) and len(nxt):
            p, n = prev[-1], nxt[0]
            w = (i - p) / (n - p)
            c[i] = (1 - w) * c[p] + w * c[n]
    # trailing end: continue the last direction
    for i in range(idx[-1] + 1, len(c)):
        d = c[i - 1] - c[i - 2] if i >= 2 else rng.normal(size=3)
        c[i] = c[i - 1] + d / (np.linalg.norm(d) + 1e-10) * TYPICAL_STEP
    # leading end: random walk backwards
    for i in range(idx[0] - 1, -1, -1):
        d = rng.normal(size=3)
        c[i] = c[i + 1] - d / (np.linalg.norm(d) + 1e-10) * TYPICAL_STEP
    return np.nan_to_num(c)


def basic_helix(n: int, radius=10.0, rise=2.5, twist=0.6) -> np.ndarray:
    """Simple helix used when nothing better is available."""
    a = np.arange(n) * twist
    return np.column_stack([radius * np.cos(a), radius * np.sin(a), np.arange(n) * rise])
