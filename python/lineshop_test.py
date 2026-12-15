"""Väg B: ger spel till bästa odds bland bolagen värde, utan egen modell?

Kör:  python lineshop_test.py E0,E1,...   -> ../reports/oddsjamforelse.txt

Regel (allt känt före avspark): rättvis sannolikhet = Pinnacles öppningsodds utan
marginal. Spela det utfall där bästa odds (Max/BbMx) × rättvis P − 1 är störst,
om det överstiger tröskeln. CLV mäts mot Pinnacles stängning utan marginal.
Bara matcher där Pinnacle har både öppning och stängning används.

Varning: "bästa odds" i football-data är det högsta bland många bolag och kan
vara ett pris som inte gick att spela på (gammalt, låg maxinsats, begränsat konto).
Positivt CLV här är därför ett tak, inte en garanti.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from step3_model import LABELS, outcome

HERE = Path(__file__).parent
THRESHOLDS = [0.0, 0.02, 0.05]


def fair(df, prefix):
    p = 1 / df[[f"{prefix}_h", f"{prefix}_d", f"{prefix}_a"]].to_numpy(float)
    return p / p.sum(axis=1, keepdims=True)


def bets(df, t, src="max"):
    po, pc = fair(df, "open"), fair(df, "close")
    mx = df[[f"{src}_h", f"{src}_d", f"{src}_a"]].to_numpy(float)
    edge = po * mx - 1
    pick = edge.argmax(axis=1)
    r = np.arange(len(df))
    keep = edge[r, pick] > t
    won = outcome(df["hg"], df["ag"]) == pick
    odds = mx[r, pick]
    return pd.DataFrame({"season": df["season"].to_numpy(), "odds": odds,
                         "clv": odds * pc[r, pick] - 1,
                         "profit": np.where(won, odds - 1, -1.0)})[keep]


def run(leagues, src="max"):
    lines = [f"Oddskälla: {src}", "Oddsjämförelse: spel till bästa odds när de överstiger Pinnacles rättvisa öppningspris.",
             "CLV mot Pinnacles stängning utan marginal. ± = standardfel.", "",
             f"{'Liga':<6}{'Tröskel':>8}{'Spel':>7}{'ROI':>8}{'CLV':>8}{'±':>6}{'CLV>0':>7}  Senaste 2 säs. CLV"]
    for lg in leagues:
        df = pd.read_csv(HERE / "data" / f"{lg}_matches.csv")
        df = df[(df["odds_src"] == "pinnacle") & df["hg"].notna()
                & df[[f"{src}_h", f"{src}_d", f"{src}_a"]].notna().all(axis=1)].reset_index(drop=True)
        for t in THRESHOLDS:
            b = bets(df, t, src)
            if len(b) < 2:
                continue
            recent = b[b["season"] >= sorted(df["season"].unique())[-2]]
            lines.append(f"{lg:<6}{t:>8.0%}{len(b):>7}{b['profit'].mean():>8.1%}{b['clv'].mean():>8.1%}"
                         f"{b['clv'].std(ddof=1) / np.sqrt(len(b)):>6.1%}{(b['clv'] > 0).mean():>7.0%}"
                         f"  {recent['clv'].mean():+.1%} ({len(recent)} spel)")
    return "\n".join(lines)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lg = (sys.argv[1] if len(sys.argv) > 1 else "E0").split(",")
    txt = "\n\n".join(run(lg, s) for s in ("max", "bk", "b365"))
    (HERE.parent / "reports" / "oddsjamforelse.txt").write_text(txt, encoding="utf-8")
    print(txt)
