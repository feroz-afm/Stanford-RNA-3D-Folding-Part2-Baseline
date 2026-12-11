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


def generate_rna_structure(sequence: str, seed: int | None = None) -> np.ndarray:
    """De novo fold: helical start, then a random chain that bends toward complementary bases."""
    from scipy.spatial.transform import Rotation

    rng = np.random.default_rng(seed)
    n = len(sequence)
    c = np.zeros((n, 3))
    c[: min(3, n)] = basic_helix(min(3, n))
    direction = np.array([0.0, 0.0, 1.0])
    for i in range(3, n):
        comp = PAIRS.get(sequence[i])
        pair = next((j for j in range(max(0, i - 15), i) if sequence[j] == comp), -1)
        if pair >= 0 and i - pair <= 10 and rng.random() < 0.7:
            center = c[:i].mean(axis=0)
            to_center = center - c[pair]
            to_center /= np.linalg.norm(to_center) + 1e-10
            c[i] = c[pair] + to_center * (10.0 + rng.uniform(-1, 1)) + rng.normal(size=3) * 2.0
            direction = rng.normal(0, 0.3, 3)
            direction /= np.linalg.norm(direction) + 1e-10
        else:
            if rng.random() < 0.3:
                axis = rng.normal(size=3)
                axis /= np.linalg.norm(axis) + 1e-10
                direction = Rotation.from_rotvec(rng.uniform(0.2, 0.6) * axis).apply(direction)
            else:
                direction = direction + rng.normal(0, 0.15, 3)
                direction /= np.linalg.norm(direction) + 1e-10
            c[i] = c[i - 1] + rng.uniform(3.5, 4.5) * direction
    return c


def refine(coords, sequence: str, confidence: float = 1.0, cfg: Config | None = None):
    """Confidence-aware constraints: C1'-C1' bond length, clash removal, light base pairing.

    Strength is ``0.8 * (1 - min(confidence, 0.8))``, so good templates are barely moved.
    """
    cfg = cfg or Config()
    c = np.array(coords, dtype=float)
    n = len(sequence)
    strength = 0.8 * (1.0 - min(confidence, 0.8))

    target = (cfg.seq_min_dist + cfg.seq_max_dist) / 2
    for i in range(n - 1):
        d = np.linalg.norm(c[i + 1] - c[i])
        if d < cfg.seq_min_dist or d > cfg.seq_max_dist:
            u = (c[i + 1] - c[i]) / (d + 1e-10)
            c[i + 1] = c[i] + u * (d + (target - d) * strength)

    diff = c[:, None, :] - c[None, :, :]
    dist = np.linalg.norm(diff, axis=-1)
    for i, j in zip(*np.where((dist < cfg.clash_dist) & (dist > 0))):
        if j - i <= 1:
            continue
        u = (c[j] - c[i]) / (np.linalg.norm(c[j] - c[i]) + 1e-10)
        shift = (cfg.clash_dist - dist[i, j]) * strength / 2
        c[i] -= u * shift
        c[j] += u * shift

    if strength > 0.3:
        for i in range(n):
            comp = PAIRS.get(sequence[i])
            for j in range(i + 3, min(i + 20, n)):
                if sequence[j] == comp:
                    d = np.linalg.norm(c[i] - c[j])
                    if 8.0 < d < 14.0:
                        u = (c[j] - c[i]) / (d + 1e-10)
                        shift = (cfg.pair_dist - d) * strength * 0.3 / 2
                        c[i] -= u * shift
                        c[j] += u * shift
                        break
    return c
