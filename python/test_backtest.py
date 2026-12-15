"""Test (steg 4): walk-forward läcker inte, spelregeln använder öppningsodds,
CLV räknas rätt och Kelly-insatsen håller taket 2 %."""
import numpy as np
import pandas as pd
import pytest

from step4_backtest import daily_walk_forward, kelly, load, place_bets

P = ["full_lr_H", "full_lr_D", "full_lr_A"]


@pytest.fixture(scope="module")
def small():
    d = load("E0")
    start = d.loc[d["season"] == 1617, "date"].min()
    return d[d["date"] < start + pd.Timedelta(days=30)].reset_index(drop=True)


def test_walk_forward_ignores_same_day_and_later(small):
    days = sorted(small.loc[small["season"] == 1617, "date"].unique())
    D = days[len(days) // 2]
    full = daily_walk_forward(small, 1617)
    cut = small[small["date"] <= D].copy()
    rng = np.random.default_rng(0)
    today = cut["date"] == D                 # dagens egna resultat får inte påverka
    cut.loc[today, "y"] = rng.integers(0, 3, today.sum())
    part = daily_walk_forward(cut, 1617)
    a = full[full["date"] == D][P].to_numpy()
    b = part[part["date"] == D][P].to_numpy()
    assert len(a) and np.allclose(a, b)


def synth():
    return pd.DataFrame({
        "date": pd.to_datetime(["2020-01-01"] * 3 + ["2020-01-02"]),
        "match_id": list("abcd"), "y": [0, 2, 1, 0],
        "full_lr_H": [0.60, 0.30, 0.34, 0.50], "full_lr_D": [0.25, 0.30, 0.33, 0.30],
        "full_lr_A": [0.15, 0.40, 0.33, 0.20],
        "open_h": [2.0, 3.0, 2.9, 2.2], "open_d": [3.5, 3.4, 3.0, 3.4], "open_a": [6.0, 2.6, 3.0, 4.0],
        "close_H": [0.52, 0.30, 0.34, 0.45], "close_D": [0.28, 0.30, 0.33, 0.30],
        "close_A": [0.20, 0.40, 0.33, 0.25]})


def test_bet_rule_and_clv():
    b = place_bets(synth(), "full_lr", 0.05)
    # a: H edge 0.20; b: A edge 0.04 -> ingen; c: X edge -0.01 -> ingen; d: H edge 0.10
    assert list(b["match_id"]) == ["a", "d"] and list(b["pick"]) == ["H", "H"]
    assert np.allclose(b["clv"], [2.0 * 0.52 - 1, 2.2 * 0.45 - 1])
    assert np.allclose(b["profit"], [1.0, 1.2])


def test_decision_ignores_closing_odds():
    s = synth()
    t = s.copy()
    t[["close_H", "close_D", "close_A"]] = [[0.1, 0.1, 0.8]] * 4
    assert list(place_bets(s, "full_lr", 0.0)["match_id"]) == list(place_bets(t, "full_lr", 0.0)["match_id"])


def test_kelly_cap():
    b = kelly(place_bets(synth(), "full_lr", 0.0))
    bank_before = np.concatenate([[1.0], b["k_bank"].to_numpy()[:-1]])
    first_of_day = ~b["date"].duplicated()
    start = pd.Series(np.where(first_of_day, bank_before, np.nan)).ffill().to_numpy()
    assert (b["k_stake"] <= 0.02 * start + 1e-12).all() and (b["k_stake"] > 0).all()
