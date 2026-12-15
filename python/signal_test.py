"""Kontroll av värdesignalerna i step5_drift.py (samma regel, historiska matcher).

Kör:  python signal_test.py   -> ../reports/signaltest.txt

Regel (allt känt före avspark): rättvis P = marknadssnittets öppningsodds (Avg) utan
marginal (power). Värde = bästa odds × rättvis P − 1 för utfallet med störst värde.
CLV = bästa odds × rättvis P vid stängning (Avg, power) − 1.
Urval: säsong 2025/26 och 2026/27, alla tio ligor, rader där oddskällan är Avg och
öppning, stängning, bästa odds och resultat finns.
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from odds import power_fair
from step3_model import outcome
from step5_drift import BUCKETS, LEAGUES, value_signals

HERE = Path(__file__).parent
SEASONS = [2526, 2627]
THRESHOLDS = [0.0, 0.01, 0.02]


def load():
    parts = []
    for lg in LEAGUES:
        df = pd.read_csv(HERE / "data" / f"{lg}_matches.csv")
        cols = [f"{p}_{k}" for p in ("open", "close", "max") for k in "hda"]
        df = df[df["season"].isin(SEASONS) & (df["odds_src"] == "avg") & df["hg"].notna()
                & df[cols].notna().all(axis=1)].copy()
        df["league"] = lg
        parts.append(df)
    return pd.concat(parts, ignore_index=True)


def run():
    df = load()
    po = power_fair(df[["open_h", "open_d", "open_a"]].to_numpy())
    pc = power_fair(df[["close_h", "close_d", "close_a"]].to_numpy())
    best = df[["max_h", "max_d", "max_a"]].to_numpy(float)
    pick, val = value_signals(po, best)
    r = np.arange(len(df))
    odds = best[r, pick]
    clv = odds * pc[r, pick] - 1
    profit = np.where(outcome(df["hg"], df["ag"]) == pick, odds - 1, -1.0)
    lines = ["Signaltest: regeln i step5_drift.py på historiska matcher.",
             f"Säsonger {SEASONS}, alla tio ligor, {len(df)} matcher med Avg-odds.",
             "CLV mot marknadssnittets stängning utan marginal (power). ± = standardfel.", "",
             f"{'Tröskel':>8}{'Spel':>7}{'CLV':>8}{'±':>6}{'CLV>0':>7}{'ROI':>8}{'±':>7}"]
    for t in THRESHOLDS:
        k = val >= t if t > 0 else val > 0
        c, p = clv[k], profit[k]
        lines.append(f"{t:>8.0%}{k.sum():>7}{c.mean():>8.1%}{c.std(ddof=1) / np.sqrt(k.sum()):>6.1%}"
                     f"{(c > 0).mean():>7.0%}{p.mean():>8.1%}{p.std(ddof=1) / np.sqrt(k.sum()):>7.1%}")
    lines += ["", "Kalibrering, alla matcher (utfallet med störst värde):", f"{'Värde':<11}{'Matcher':>8}{'CLV':>8}{'±':>6}"]
    summary = {"seasons": "2025/26–2026/27", "matches": int(len(df)), "thresholds": [], "buckets": []}
    for lo, hi, name in BUCKETS:
        k = (val >= lo) & (val < hi)
        se = clv[k].std(ddof=1) / np.sqrt(k.sum())
        lines.append(f"{name:<11}{k.sum():>8}{clv[k].mean():>8.1%}{se:>6.1%}")
        summary["buckets"].append({"bucket": name, "n": int(k.sum()), "clv": float(clv[k].mean()), "se": float(se)})
    for t in THRESHOLDS[1:]:
        k = val >= t
        summary["thresholds"].append({"threshold": t, "n": int(k.sum()), "clv": float(clv[k].mean()),
                                      "se": float(clv[k].std(ddof=1) / np.sqrt(k.sum())),
                                      "roi": float(profit[k].mean())})
    (HERE.parent / "reports" / "signaltest.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1),
                                                            encoding="utf-8")
    lines += ["", "Per liga vid 1 %:", f"{'Liga':<6}{'Spel':>6}{'CLV':>8}{'ROI':>8}"]
    k1 = val >= 0.01
    for lg in LEAGUES:
        m = k1 & (df["league"] == lg).to_numpy()
        if m.sum():
            lines.append(f"{lg:<6}{m.sum():>6}{clv[m].mean():>8.1%}{profit[m].mean():>8.1%}")
    return "\n".join(lines)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    txt = run()
    (HERE.parent / "reports" / "signaltest.txt").write_text(txt, encoding="utf-8")
    print(txt)
