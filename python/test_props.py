"""Tester för detaljspelen (props.py). Skriver inga filer."""
import numpy as np
import pandas as pd

import props


def _df(n=400, seed=1):
    rng = np.random.default_rng(seed)
    teams = [f"Lag{i}" for i in range(10)]
    rows = []
    for i in range(n):
        h, a = rng.choice(len(teams), 2, replace=False)
        row = {"date": pd.Timestamp("2024-08-01") + pd.Timedelta(days=i), "season": "2425" if i < 200 else "2526",
               "home": teams[h], "away": teams[a]}
        for hc, ac, _, _ in props.STATS.values():
            row[hc], row[ac] = rng.poisson(5), rng.poisson(4)
        rows.append(row)
    return pd.DataFrame(rows)


ALPHA = np.full((len(props.KEYS), 1), 0.05)


def test_no_leakage():
    """Grundregel 1: prognosen för en match får inte ändras av den matchens eller senare matchers utfall."""
    df = _df()
    base = props.walk(df, ALPHA)[1]
    changed = df.copy()
    cols = [c for v in props.STATS.values() for c in v[:2]]
    changed.loc[300:, cols] = 99
    alt = props.walk(changed, ALPHA)[1]
    first = next(i for i, r in enumerate(base) if r[0] == df.loc[300, "date"])
    for b, c in zip(base[:first + 2], alt[:first + 2]):
        assert np.allclose(b[2], c[2])
    assert not np.allclose(base[-1][2], alt[-1][2])     # senare prognoser ska däremot påverkas


def test_p_over():
    assert abs(props.p_over([5.0], None, 4.5)[0] - 0.5595) < 1e-3      # Poisson(5): minst 5
    assert abs(props.p_over([5.0], None, 5.5)[0] - 0.3840) < 1e-3
    p = props.pmf([5.0], 15, 60)
    assert abs(p.sum() - 1) < 1e-6 and abs((p * np.arange(61)).sum() - 5.0) < 1e-4   # väntevärdet stämmer
    assert props.p_over([5.0], 15, 8.5)[0] > props.p_over([5.0], None, 8.5)[0]       # större spridning ger tjockare svans
    # Hel linje: exakt 5 ger insatsen tillbaka. Chansen räknas bland övriga utfall: P(>5) / (P(>5) + P(<5)).
    over, under = props.p_over([5.0], None, 5.5)[0], 1 - props.p_over([5.0], None, 4.5)[0]
    assert abs(props.p_over([5.0], None, 5.0)[0] - over / (over + under)) < 1e-9
    assert abs(props.p_over([5.0], None, 5.0)[0] - 0.4658) < 1e-3


def test_alpha_zero_is_league_average():
    """alpha 0 (röda kort): alla lag får ligans snitt."""
    df = _df()
    R, out = props.walk(df, np.zeros((len(props.KEYS), 1)))
    assert np.allclose(out[-2][2][:, 0], out[-2][5])
