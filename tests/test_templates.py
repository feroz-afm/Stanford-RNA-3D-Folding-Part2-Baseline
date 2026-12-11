import numpy as np
import pandas as pd
import pytest

pytest.importorskip("Bio")

from rna3d.templates import align, find_similar_sequences, similarity  # noqa: E402


def test_identical_alignment_scores_max():
    aq, at, score = align("ACGUACGU", "ACGUACGU")
    assert aq == at == "ACGUACGU" and score == 16
    assert similarity(score, "ACGUACGU", "ACGUACGU") == 1.0


def test_temporal_cutoff_and_length_filter():
    train = pd.DataFrame({
        "target_id": ["old", "new", "long"],
        "sequence": ["ACGUACGU", "ACGUACGU", "ACGUACGU" * 3],
        "temporal_cutoff": ["2020-01-01", "2025-01-01", "2020-01-01"],
    })
    coords = {t: np.zeros((len(s), 3)) for t, s in zip(train.target_id, train.sequence)}
    hits = find_similar_sequences("ACGUACGU", train, coords, temporal_cutoff="2022-01-01")
    assert [h[0] for h in hits] == ["old"]
