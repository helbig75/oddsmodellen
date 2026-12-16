"""Tester för över/under: värde, facit, inget läckage och kreditgränsen. Inga riktiga anrop."""
import calendar
from datetime import date, datetime

import numpy as np
import pandas as pd

import odds_api as api
import totals

TODAY = pd.Timestamp("2030-01-04")


def _odds(best=(2.10, 1.80), fetched="2030-01-04 07:00"):
    return pd.DataFrame([{"date": pd.Timestamp("2030-01-05"), "time": "15:00", "home": "A", "away": "B",
                          "avg_o": 1.95, "avg_u": 1.87, "best_o": best[0], "best_u": best[1],
                          "book_o": "X", "book_u": "Y", "n_books": 9, "fetched": fetched}])


def _res(hg=np.nan, ag=np.nan, close=(1.80, 2.02)):
    return pd.DataFrame([{"match_id": "E0_20300105_A_B", "hg": hg, "ag": ag,
                          "close_over": close[0], "close_under": close[1]}])


def test_fair_value_and_stake():
    r = totals.forecast(_odds(), "E0", TODAY).iloc[0]
    assert np.isclose(r.fair_o + r.fair_u, 1) and r.pick == "over"
    assert np.isclose(r.value, 2.10 * r.fair_o - 1) and r.value >= 0.01 and 0 < r.stake <= 0.02


def test_past_matches_are_not_forecast():
    assert len(totals.forecast(_odds(), "E0", pd.Timestamp("2030-01-06"))) == 0


def test_signal_locks_and_is_settled_once(tmp_path):
    f = tmp_path / "log.csv"
    log = totals.update_log(totals.forecast(_odds((1.90, 1.80), "tis"), "E0", TODAY), _res(), path=f)
    assert pd.isna(log.loc[0, "signal_at"])
    log = totals.update_log(totals.forecast(_odds((2.10, 1.80), "fre"), "E0", TODAY), _res(), path=f)
    assert log.loc[0, "signal_at"] == "fre" and log.loc[0, "best_o"] == 2.10
    log = totals.update_log(totals.forecast(_odds((1.80, 1.80), "lör"), "E0", TODAY), _res(), path=f)
    assert log.loc[0, "best_o"] == 2.10 and len(log) == 1
    log = totals.update_log(log.iloc[:0], _res(2, 1), path=f)
    assert np.isclose(log.loc[0, "profit"], 1.10) and log.loc[0, "clv"] > 0
    log = totals.update_log(log.iloc[:0], _res(0, 0), path=f)          # avgjord match skrivs inte om
    assert log.loc[0, "hg"] == 2 and np.isclose(log.loc[0, "profit"], 1.10)


def test_under_wins_with_two_goals_and_closing_never_changes_value(tmp_path):
    up = totals.forecast(_odds((1.80, 2.10)), "E0", TODAY)
    log = totals.update_log(up, _res(1, 1, close=(1.01, 30.0)), path=tmp_path / "log.csv")
    assert log.loc[0, "pick"] == "under" and np.isclose(log.loc[0, "profit"], 1.10)
    assert np.isclose(log.loc[0, "value"], up.iloc[0].value)


def test_only_line_2_5_and_swedish_best():
    def book(key, o, u, point=2.5):
        return {"key": key, "title": key, "markets": [{"key": "totals", "outcomes": [
            {"name": "Over", "price": o, "point": point}, {"name": "Under", "price": u, "point": point}]}]}
    books = [book(f"b{i}", 2.0, 1.8) for i in range(4)] + [
        book("betsson", 1.9, 1.85), book("pinnacle", 2.4, 1.6), book("nordicbet", 9.0, 9.0, point=3.5),
        book("matchbook", 9.0, 9.0)]
    ev = [{"home_team": "A", "away_team": "B", "commence_time": "2030-01-05T14:00:00Z", "bookmakers": books}]
    (row,) = api.total_rows(ev, lambda n: n, "fre")
    assert row["best_o"] == 1.9 and row["book_o"] == "betsson" and row["n_books"] == 6
    ev[0]["bookmakers"] = books[4:]                                    # för få bolag -> ingen rad
    assert api.total_rows(ev, lambda n: n, "fre") == []


def test_month_budget_never_exceeded():
    """Alla schemalagda körningar varje månad 2027–2028 ryms under gränsen, även med över/under."""
    per_run = api.COST_PER_CALL * len(api.SPORT)
    for year in (2027, 2028):
        for month in range(1, 13):
            used = 0
            for d in range(1, calendar.monthrange(year, month)[1] + 1):
                day = date(year, month, d)
                if day.weekday() not in api.RUN_DAYS:
                    continue
                used += per_run
                if day.weekday() == api.TOTALS_DAY:
                    for _ in api.SPORT:
                        if used + api.COST_PER_CALL + api.h2h_reserve(day) <= api.MAX_PER_MONTH:
                            used += api.COST_PER_CALL
            assert used <= api.MAX_PER_MONTH < 500
