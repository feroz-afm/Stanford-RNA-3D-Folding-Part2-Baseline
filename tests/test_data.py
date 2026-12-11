import numpy as np
import pandas as pd

from rna3d.data import base_composition, process_labels, sequential_distances, target_id


def _labels():
    return pd.DataFrame({
        "ID": ["T1_2", "T1_1", "R_A_1", "R_A_2"],
        "resid": [2, 1, 1, 2],
        "x_1": [6.0, 0.0, 1.0, 1.0], "y_1": [0, 0, 0, np.nan], "z_1": [0, 0, 0, 0],
    })


def test_target_id_keeps_inner_underscores():
    assert target_id("R_A_12") == "R_A"


def test_process_labels_sorts_by_resid():
    d = process_labels(_labels())
    assert set(d) == {"T1", "R_A"}
    assert d["T1"][:, 0].tolist() == [0.0, 6.0]


def test_sequential_distances_drop_nan():
    d = process_labels(_labels())
    assert sequential_distances(d["T1"]).tolist() == [6.0]
    assert len(sequential_distances(d["R_A"])) == 0


def test_base_composition_percentages():
    comp = base_composition(["AACG", "UX"])
    assert comp == {"A": 40.0, "C": 20.0, "G": 20.0, "U": 20.0}
