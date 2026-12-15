"""Gemensamma oddsfunktioner."""
import numpy as np


def power_fair(odds):
    """Rättvisa sannolikheter med power-metoden: hitta k så att sum((1/odds)^k) = 1.

    Tar bort mer marginal från skrällar än från favoriter, vilket stämmer bättre med
    utfallen än proportionell borttagning (se LOGG.md 2026-12-15).
    odds: array (n, 3). Rader med saknade odds ger NaN.
    """
    q = 1 / np.asarray(odds, float)
    lo, hi = np.ones(len(q)), np.full(len(q), 3.0)
    for _ in range(50):
        k = (lo + hi) / 2
        s = (q ** k[:, None]).sum(axis=1)
        lo, hi = np.where(s > 1, k, lo), np.where(s > 1, hi, k)
    p = q ** k[:, None]
    return p / p.sum(axis=1, keepdims=True)
