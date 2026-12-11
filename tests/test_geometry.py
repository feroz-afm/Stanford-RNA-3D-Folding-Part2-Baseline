import numpy as np

from rna3d.geometry import (basic_helix, fill_gaps, generate_rna_structure, map_alignment,
                            refine)


def test_map_alignment_handles_gaps():
    tc = np.arange(12, dtype=float).reshape(4, 3)
    out = map_alignment("AC-GU", "ACAG-", tc)
    assert out.shape == (4, 3)
    assert np.array_equal(out[0], tc[0]) and np.array_equal(out[2], tc[3])
    assert np.isnan(out[3]).all()


def test_fill_gaps_interpolates_and_extends():
    c = np.array([[0, 0, 0], [np.nan] * 3, [2, 0, 0], [np.nan] * 3], float)
    out = fill_gaps(c, np.random.default_rng(0))
    assert not np.isnan(out).any()
    assert np.allclose(out[1], [1, 0, 0])
    assert np.isclose(np.linalg.norm(out[3] - out[2]), 4.0)


def test_fill_gaps_all_nan_returns_helix():
    assert np.allclose(fill_gaps(np.full((5, 3), np.nan)), basic_helix(5))


def test_de_novo_is_seeded_and_shaped():
    a = generate_rna_structure("GGGAAACCC" * 3, seed=1)
    b = generate_rna_structure("GGGAAACCC" * 3, seed=1)
    assert a.shape == (27, 3) and np.allclose(a, b)


def test_refine_keeps_shape_and_moves_low_confidence_more():
    seq = "ACGU" * 5
    c = basic_helix(20) * 0.3
    hi = refine(c, seq, confidence=0.8)
    lo = refine(c, seq, confidence=0.1)
    assert np.abs(hi - c).sum() < np.abs(lo - c).sum()
    assert lo.shape == c.shape and not np.allclose(lo, c)
