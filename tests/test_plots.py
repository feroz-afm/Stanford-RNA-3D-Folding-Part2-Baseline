import numpy as np

from rna3d.geometry import basic_helix
from rna3d.plots import plot_base_composition, plot_distance_histograms, plot_predictions


def test_plots_save(tmp_path):
    comp = {"A": 25, "C": 25, "G": 25, "U": 25}
    plot_base_composition({"Train": comp}, tmp_path / "a.png")
    plot_distance_histograms([5.9, 6.0, np.nan], [10, 20, np.nan], tmp_path / "b.png")
    plot_predictions("T", "ACGU" * 3, [basic_helix(12)] * 5, tmp_path / "c.png")
    assert len(list(tmp_path.glob("*.png"))) == 3
