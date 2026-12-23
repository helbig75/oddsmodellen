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


# --- Facit: låsning av signaler, CLV på alla matcher, oddskontroll -------------------------
import step5_drift as s5


def _up(mid, value, best=(2.0, 3.5, 4.0), date="2030-01-05"):
    fair = np.array([0.5, 0.28, 0.22])
    return pd.DataFrame([{
        "match_id": mid, "date": pd.Timestamp(date), "time": "15:00", "home": "A", "away": "B",
        "elo_H": .4, "elo_D": .3, "elo_A": .3, "fair_H": fair[0], "fair_D": fair[1], "fair_A": fair[2],
        "open_h": 1.9, "open_d": 3.4, "open_a": 3.9, "best_h": best[0], "best_d": best[1], "best_a": best[2],
        "pick": "H", "value": value, "margin": 0.05, "pin_h": np.nan, "pin_d": np.nan, "pin_a": np.nan}])


def _res(mid, hg, ag, close=(1.8, 3.6, 4.4)):
    return pd.DataFrame([{"match_id": mid, "hg": hg, "ag": ag,
                          "close_h": close[0], "close_d": close[1], "close_a": close[2]}])


def test_signal_locks_when_it_first_appears(tmp_path, monkeypatch):
    monkeypatch.setattr(s5, "LOG", tmp_path / "log.csv")
    empty = _res("x", np.nan, np.nan)
    log = s5.update_log("E0", _up("m1", -0.02), empty, "tis")
    assert pd.isna(log.loc[0, "signal_at"])
    log = s5.update_log("E0", _up("m1", 0.03, best=(2.06, 3.5, 4.0)), empty, "fre")
    assert log.loc[0, "signal_at"] == "fre" and log.loc[0, "best_h"] == 2.06
    log = s5.update_log("E0", _up("m1", -0.05, best=(1.9, 3.5, 4.0)), empty, "lör")   # värdet försvann
    assert log.loc[0, "signal_at"] == "fre" and log.loc[0, "best_h"] == 2.06 and len(log) == 1


def test_clv_for_all_matches_but_profit_only_for_signals(tmp_path, monkeypatch):
    monkeypatch.setattr(s5, "LOG", tmp_path / "log.csv")
    up = pd.concat([_up("sig", 0.03), _up("non", -0.02)], ignore_index=True)
    s5.update_log("E0", up, _res("x", np.nan, np.nan), "tis")
    res = pd.concat([_res("sig", 2, 0), _res("non", 0, 1)], ignore_index=True)
    log = s5.update_log("E0", up.iloc[:0], res, "lör").set_index("match_id")
    assert log.loc["sig", "profit"] == 1.0 and pd.notna(log.loc["sig", "clv"])
    assert pd.isna(log.loc["non", "profit"]) and pd.notna(log.loc["non", "mclv"])
    assert np.isclose(log.loc["sig", "clv"], log.loc["sig", "mclv"])


def test_settled_match_is_never_rewritten(tmp_path, monkeypatch):
    monkeypatch.setattr(s5, "LOG", tmp_path / "log.csv")
    s5.update_log("E0", _up("m", -0.02), _res("m", 1, 1), "tis")
    log = s5.update_log("E0", _up("m", 0.05), _res("m", 1, 1), "fre")
    assert pd.isna(log.loc[0, "signal_at"]) and pd.isna(log.loc[0, "profit"])


def test_kelly_capped_and_zero_without_value():
    st = s5.kelly(np.array([0.005, 0.02, 0.5]), np.array([2.0, 2.0, 2.0]))
    assert st[0] == 0 and np.isclose(st[1], 0.25 * 0.02) and st[2] == s5.KELLY_CAP


def test_calibration_buckets_cover_all_values():
    log = pd.DataFrame({"value": [-0.03, 0.005, 0.015, 0.04], "mclv": [-0.02, 0.0, 0.01, 0.06]})
    cal = s5.calibration(log)
    assert [c["n"] for c in cal] == [1, 1, 1, 1] and np.isclose(cal[3]["clv"], 0.06)


def test_odds_checks_flag_arbitrage_and_suspicious_value():
    up = forecast(DF, TODAY)
    assert {"margin", "arb", "check", "stake"} <= set(up.columns)
    best = up[["best_h", "best_d", "best_a"]].to_numpy(float)
    assert (up["arb"] == ((1 / best).sum(axis=1) < 1)).all()
    assert (up["check"] == (up["value"] >= s5.CHECK)).all()


def test_no_signal_on_odds_that_are_not_from_swedish_books():
    up = forecast(DF, TODAY).head(4).copy()
    up["odds_src"] = ["manual", "pinnacle", "avg", "manual"]
    before = up.copy()
    out = s5.only_playable(up)
    res = (up["odds_src"] != "manual").to_numpy()
    assert out.loc[res, ["best_h", "best_d", "best_a", "value"]].isna().all().all()
    assert not out.loc[res, ["arb", "check"]].to_numpy().any() and (out.loc[res, "stake"] == 0).all()
    cols = ["best_h", "value", "stake", "fair_H"]
    assert out.loc[~res, cols].equals(before.loc[~res, cols])          # svenska odds rörs inte
    assert out.loc[res, "fair_H"].equals(before.loc[res, "fair_H"])    # rättvis chans visas fortfarande


def test_match_without_swedish_odds_first_gets_its_first_real_forecast(tmp_path, monkeypatch):
    """En match som först syns utan svenska odds (värde saknas, t.ex. när oddstjänsten inte svarat)
    ska få den första riktiga prognosen inskriven senare. Annars räknas aldrig dess CLV i
    kalibreringen, fast den ska räknas för alla matcher."""
    monkeypatch.setattr(s5, "LOG", tmp_path / "log.csv")
    empty = _res("x", np.nan, np.nan)
    s5.update_log("E0", _up("m", np.nan, best=(np.nan, np.nan, np.nan)), empty, "tis")
    log = s5.update_log("E0", _up("m", 0.004, best=(2.01, 3.5, 4.0)), empty, "ons")
    assert log.loc[0, "value"] == 0.004 and log.loc[0, "best_h"] == 2.01 and pd.isna(log.loc[0, "signal_at"])
    log = s5.update_log("E0", _up("m", -0.03, best=(1.94, 3.5, 4.0)), empty, "tor")   # sedan låst
    assert log.loc[0, "value"] == 0.004 and log.loc[0, "logged"] == "tis"
    log = s5.update_log("E0", _up("m", 0.004).iloc[:0], _res("m", 1, 0), "lör")
    assert pd.notna(log.loc[0, "mclv"]) and pd.isna(log.loc[0, "profit"])
