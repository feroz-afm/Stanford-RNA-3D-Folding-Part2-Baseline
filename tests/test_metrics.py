import numpy as np
from scipy.spatial.transform import Rotation

from rna3d.geometry import basic_helix
from rna3d.metrics import best_of_n, d0, tm_score


def test_identical_and_rigidly_moved_structures_score_one():
    ref = basic_helix(40)
    moved = Rotation.from_euler("xyz", [30, 60, 90], degrees=True).apply(ref) + 50
    assert np.isclose(tm_score(ref, ref), 1.0)
    assert np.isclose(tm_score(moved, ref), 1.0)


def test_random_structure_scores_low():
    ref = basic_helix(60)
    rnd = np.random.default_rng(0).normal(scale=30, size=ref.shape)
    assert tm_score(rnd, ref) < 0.3


def test_d0_branches():
    assert d0(10) == 0.3 and d0(25) == 0.7 and d0(100) > 3


def test_best_of_n_picks_max():
    ref = basic_helix(30)
    assert np.isclose(best_of_n([ref + 100, np.zeros_like(ref)], ref), 1.0)
