"""Template search: global alignment against training sequences."""
from __future__ import annotations

from .config import Config


def _aligner(cfg: Config):
    from Bio import Align

    a = Align.PairwiseAligner()
    a.mode = "global"
    a.match_score = cfg.match
    a.mismatch_score = cfg.mismatch
    a.open_gap_score = cfg.gap_open
    a.extend_gap_score = cfg.gap_extend
    return a


def align(query: str, template: str, cfg: Config | None = None):
    """Return ``(aligned_query, aligned_template, score)`` with ``-`` for gaps.

    Same scoring as the notebook's ``pairwise2.align.globalms(q, t, 2, -1, -10, -0.5)``,
    using the non-deprecated ``PairwiseAligner``.
    """
    cfg = cfg or Config()
    aln = _aligner(cfg).align(query, template)[0]
    return aln[0], aln[1], float(aln.score)


def similarity(score: float, query: str, template: str, match: float = 2.0) -> float:
    """Alignment score divided by the best possible score of the shorter sequence."""
    return score / (match * min(len(query), len(template)))


def find_similar_sequences(query, train_seqs, coords_dict, temporal_cutoff=None,
                           top_n=5, cfg: Config | None = None):
    """Top-``top_n`` templates as ``(target_id, sequence, similarity, coords)``.

    Only training targets released **before** ``temporal_cutoff`` are used, so no
    structure from the future can leak into a prediction.
    """
    cfg = cfg or Config()
    df = train_seqs
    if temporal_cutoff is not None:
        df = df[df["temporal_cutoff"] < temporal_cutoff]
    hits = []
    for tid, seq in zip(df["target_id"], df["sequence"]):
        if tid not in coords_dict:
            continue
        if abs(len(seq) - len(query)) / max(len(seq), len(query)) > cfg.max_length_diff:
            continue
        _, _, score = align(query, seq, cfg)
        hits.append((tid, seq, similarity(score, query, seq, cfg.match), coords_dict[tid]))
    hits.sort(key=lambda h: h[2], reverse=True)
    return hits[:top_n]
