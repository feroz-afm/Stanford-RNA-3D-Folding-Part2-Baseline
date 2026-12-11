import numpy as np
import pandas as pd
import pytest

pytest.importorskip("Bio")

from rna3d.geometry import basic_helix  # noqa: E402
from rna3d.predict import (build_submission, predict_rna_structures, stable_seed,  # noqa: E402
                           submission_columns, submission_rows)


def _train():
    seqs = ["GGGAAACCCUUU", "GGGAAACCCUUA", "ACGUACGUACGU"]
    df = pd.DataFrame({"target_id": ["a", "b", "c"], "sequence": seqs,
                       "temporal_cutoff": ["2020-01-01"] * 3})
    return df, {t: basic_helix(len(s)) for t, s in zip(df.target_id, seqs)}


def test_five_predictions_with_de_novo_top_up():
    df, coords = _train()
    preds = predict_rna_structures("GGGAAACCCUUU", "q", df, coords, 5, "2030-01-01")
    assert len(preds) == 5 and all(p.shape == (12, 3) for p in preds)


def test_stable_seed_is_deterministic():
    assert stable_seed("8ZNQ", 2) == stable_seed("8ZNQ", 2)


def test_submission_format():
    preds = [np.zeros((3, 3))] * 5
    df = build_submission(submission_rows("T", "ACG", preds))
    assert list(df.columns) == submission_columns() and len(df.columns) == 18
    assert df["ID"].tolist() == ["T_1", "T_2", "T_3"]
