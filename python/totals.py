"""Över/under 2,5 mål: värdesignaler och facit. Samma regler som 1X2 i step5_drift.py.

Rättvis P = snittets odds utan marginal (power). Värde = bästa svenska odds × rättvis P − 1.
Testat i totals_test.py (reports/totalstest.txt). Oddsen läses från data/<LIGA>_api_totals.csv,
som odds_api.py skriver på fredagar. Ingen målmodell används: den tillförde inget i testet.

Facit (data/totals_log.csv), allt före avspark:
- En match loggas första gången den syns. Blir den en signal i en senare hämtning låses den då.
- En låst signal ändras aldrig. En avgjord match skrivs aldrig om.
- CLV mot snittets stängning för alla matcher (mclv), CLV och vinst för signaler (clv, profit).
"""
import json

import numpy as np
import pandas as pd

import step5_drift as s5
from odds import power_fair

SIDES = ("over", "under")
LOG = s5.HERE / "data" / "totals_log.csv"
LOG_COLS = ["logged", "league", "match_id", "date", "time", "home", "away",
            "fair_o", "fair_u", "avg_o", "avg_u", "best_o", "best_u", "book_o", "book_u", "n_books",
            "pick", "value", "close_o", "close_u", "hg", "ag", "clv", "profit", "mclv", "signal_at"]
SNAP = ["fair_o", "fair_u", "avg_o", "avg_u", "best_o", "best_u", "book_o", "book_u", "n_books", "pick", "value"]
TEXT = ["logged", "league", "match_id", "time", "home", "away", "book_o", "book_u", "pick", "signal_at"]


def forecast(odds, lg, today, days_ahead=s5.DAYS_AHEAD):
    """Rättvis chans, värde och insats för kommande matcher. Använder bara oddsen före avspark."""
    d = odds[(odds["date"] >= today) & (odds["date"] < today + pd.Timedelta(days=days_ahead))].copy()
    if not len(d):
        return d
    d["match_id"] = lg + "_" + d["date"].dt.strftime("%Y%m%d") + "_" + d["home"] + "_" + d["away"]
    d["league"] = lg
    fair = power_fair(d[["avg_o", "avg_u"]].to_numpy(float))
    best = d[["best_o", "best_u"]].to_numpy(float)
    pick, val = s5.value_signals(fair, best)
    d["fair_o"], d["fair_u"] = fair[:, 0], fair[:, 1]
    d["pick"], d["value"] = np.array(SIDES)[pick], val
    d["stake"] = s5.kelly(val, best[np.arange(len(d)), pick])
    d["check"] = val >= s5.CHECK
    return d


def load_odds(lg):
    f = s5.HERE / "data" / f"{lg}_api_totals.csv"
    return pd.read_csv(f, parse_dates=["date"]) if f.exists() else None


def update_log(up, results, log=None, path=None):
    """up: forecast(). results: ligans matcher med hg, ag, close_over, close_under."""
    path = path or LOG
    if log is None:
        log = pd.read_csv(path, parse_dates=["date"]) if path.exists() else pd.DataFrame(columns=LOG_COLS)
    log = log.reindex(columns=LOG_COLS).astype({c: object for c in TEXT})
    if len(up):
        snap = up.assign(logged=up["fetched"])                       # tidpunkten då oddsen hämtades
        snap["signal_at"] = np.where(snap["value"] >= s5.VALUE, snap["fetched"], None)
        snap = snap.reindex(columns=LOG_COLS)
        pos = {mid: i for i, mid in log["match_id"].items()}
        for r in snap.itertuples(index=False):
            i = pos.get(r.match_id)
            if i is None or not pd.isna(log.at[i, "hg"]):
                continue
            if not s5.is_signal(log.at[i, "value"]) and s5.is_signal(r.value):
                for c in SNAP + ["signal_at"]:
                    log.at[i, c] = getattr(r, c)
        new = snap[~snap["match_id"].isin(log["match_id"])]
        log = new if not len(log) else pd.concat([log, new], ignore_index=True)
    res = results.set_index("match_id")
    for i, r in log.iterrows():
        if not pd.isna(r["hg"]) or r["match_id"] not in res.index:
            continue
        m = res.loc[r["match_id"]]
        if pd.isna(m["hg"]) or pd.isna(m["ag"]):
            continue
        close = [m.get("close_over", np.nan), m.get("close_under", np.nan)]
        log.at[i, "hg"], log.at[i, "ag"] = m["hg"], m["ag"]
        log.at[i, "close_o"], log.at[i, "close_u"] = close
        k = SIDES.index(r["pick"])
        odds = float(r[f"best_{'ou'[k]}"])
        clv = np.nan if any(pd.isna(x) for x in close) else odds * power_fair([close])[0, k] - 1
        log.at[i, "mclv"] = clv
        if s5.is_signal(r["value"]):
            log.at[i, "clv"] = clv
            log.at[i, "profit"] = odds - 1 if (m["hg"] + m["ag"] > 2.5) == (k == 0) else -1.0
    log = log.reindex(columns=LOG_COLS)
    path.parent.mkdir(exist_ok=True)
    log.to_csv(path, index=False)
    return log


def match_json(r):
    n = s5.num
    return {"fair": [n(r.fair_o), n(r.fair_u)], "avg": [n(r.avg_o, 2), n(r.avg_u, 2)],
            "best": [n(r.best_o, 2), n(r.best_u, 2)], "books": [str(r.book_o), str(r.book_u)],
            "pick": r.pick if r.value >= s5.VALUE else None, "value": n(r.value), "stake": n(r.stake),
            "check": bool(r.check), "n_books": int(r.n_books), "fetched": r.fetched}


def summary(log):
    """Facit för över/under, plus det historiska testet att jämföra med."""
    try:
        test = json.loads((s5.REPORTS / "totalstest.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        test = None
    settled = log[log["profit"].notna()].sort_values("date", ascending=False).head(60)
    return {"track": s5.track_record(log), "calibration": s5.calibration(log),
            "pending": int(log["value"].ge(s5.VALUE).sum() - log["profit"].notna().sum()),
            "backtest": test,
            "history": [{"date": str(pd.Timestamp(r.date).date()), "league": r.league, "home": r.home,
                         "away": r.away, "pick": r.pick,
                         "odds": s5.num(r.best_o if r.pick == "over" else r.best_u, 2),
                         "result": f"{int(r.hg)}–{int(r.ag)}", "clv": s5.num(r.clv), "profit": s5.num(r.profit, 2)}
                        for r in settled.itertuples()]}
