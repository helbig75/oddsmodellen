"""Tester för steg 5: prognosen får bara bero på matcher före 'i dag'."""
from pathlib import Path

import numpy as np
import pandas as pd

from step5_drift import forecast

HERE = Path(__file__).parent
DF = pd.read_csv(HERE / "data" / "E0_matches.csv", parse_dates=["date"])
TODAY = pd.Timestamp("2025-03-01")      # låtsas-i-dag mitt i en säsong


def test_probs_sum_to_one():
    up = forecast(DF, TODAY)
    assert len(up) > 0
    assert np.allclose(up[["elo_H", "elo_D", "elo_A"]].sum(axis=1), 1)


def test_future_results_and_closing_odds_ignored():
    rng = np.random.default_rng(1)
    fake = DF.copy()
    late = fake["date"] >= TODAY
    fake.loc[late, ["hg", "ag"]] = rng.integers(0, 6, (late.sum(), 2))
    fake.loc[late, ["close_h", "close_d", "close_a"]] = rng.uniform(1.1, 15, (late.sum(), 3))
    a, b = forecast(DF, TODAY), forecast(fake, TODAY)
    assert np.allclose(a[["elo_H", "elo_D", "elo_A"]], b[["elo_H", "elo_D", "elo_A"]])


def test_only_upcoming_window():
    up = forecast(DF, TODAY, days_ahead=8)
    assert (up["date"] >= TODAY).all() and (up["date"] < TODAY + pd.Timedelta(days=8)).all()


def test_power_fair_sums_to_one_and_shades_longshots():
    from odds import power_fair
    o = np.array([[1.5, 4.2, 7.0]])
    p = power_fair(o)
    prop = (1 / o) / (1 / o).sum()
    assert np.isclose(p.sum(), 1)
    assert p[0, 2] < prop[0, 2] and p[0, 0] > prop[0, 0]


def test_value_signal_ignores_closing_odds():
    up = forecast(DF, TODAY)
    fake = DF.copy()
    fake[["close_h", "close_d", "close_a"]] = 1.01
    up2 = forecast(fake, TODAY)
    assert (up["pick"].to_numpy() == up2["pick"].to_numpy()).all()
    assert np.allclose(up["value"], up2["value"], equal_nan=True)
