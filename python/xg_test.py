"""Hjälper xG? Jämför modeller med och utan xG-variabler (E0).

Kör:  python step2_xg.py   (först, en gång)
      python xg_test.py
Skriver reports/E0_xg.txt

Samma metod som steg 4: omträning inför varje matchdag på allt som spelats före dagen,
spel mot öppningsodds, CLV mot stängningsodds. Bara matcher med färsk xG-historik
(2016/17 – sept 2025) används, både för träning och test, så att alla varianter
jämförs på exakt samma matcher.
"""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from step2_features import FEATURES
from step2_xg import XG_FEATURES
from step3_model import LABELS, logloss
from step4_backtest import kelly, load, place_bets, summary

HERE = Path(__file__).parent
VARIANTS = {
    "elo_lr": ["elo_d"],
    "elo+xg_long": ["elo_d", "xg_long"],
    "full_lr": FEATURES,
    "full+xg_form": FEATURES + ["xg_form"],
    "full+xg_long": FEATURES + ["xg_long"],
    "full+xg_båda": FEATURES + XG_FEATURES,
}


def lr():
    return make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))


def run(lg="E0"):
    data = load(lg).merge(pd.read_csv(HERE / "data" / f"{lg}_xg_features.csv"), on="match_id")
    data = data[data["xg_fresh"] == 1].reset_index(drop=True)
    first = sorted(data["season"].unique())[1]
    test = data[(data["season"] >= first) & data["played"]].copy()
    print(f"Walk-forward per matchdag, {len(test)} matcher … (tar några minuter)")
    for day, idx in test.groupby("date").groups.items():
        train = data[(data["date"] < day) & data["played"]]
        for name, cols in VARIANTS.items():
            m = lr().fit(train[cols], train["y"].to_numpy())
            test.loc[idx, [f"{name}_{l}" for l in LABELS]] = m.predict_proba(test.loc[idx, cols])[:, np.argsort(m.classes_)]

    y = test["y"].to_numpy()
    L = [f"xG-test, {lg}: {len(test)} matcher, säsong {test['season'].min()}–{test['season'].max()} "
         "(bara matcher med färsk xG-historik)",
         "Omträning inför varje matchdag. Spel mot öppningsodds, ett spel per match.", "",
         f"{'Variant':14s} {'Log loss':>9s} {'Spel 5%':>8s} {'ROI':>7s} {'CLV':>7s} {'±2SE':>6s}"]
    res = {}
    for name in list(VARIANTS) + ["open", "close"]:
        p = test[[f"{name}_{l}" for l in LABELS]].to_numpy(float)
        line = f"{name:14s} {logloss(p, y):9.4f}"
        if name in VARIANTS:
            s = res[name] = summary(kelly(place_bets(test, name, 0.05)))
            line += f" {s['n']:8d} {s['roi']:7.1%} {s['clv']:7.1%} {2 * s['clv_se']:6.1%}"
        L.append(line)
    base, best = res["full_lr"], min((k for k in VARIANTS if "xg" in k and "full" in k),
                                     key=lambda k: logloss(test[[f"{k}_{l}" for l in LABELS]].to_numpy(float), y))
    ll = lambda k: logloss(test[[f"{k}_{l}" for l in LABELS]].to_numpy(float), y)
    L += ["", f"Bästa xG-variant: {best}. Log loss {ll('full_lr'):.4f} -> {ll(best):.4f} "
          f"({ll(best) - ll('full_lr'):+.4f}), CLV {base['clv']:.1%} -> {res[best]['clv']:.1%}."]
    ok = res[best]["n"] >= 300 and res[best]["clv"] > 0
    L.append(f"Godkänt-krav (≥300 spel och positivt CLV): {'GODKÄND' if ok else 'INTE godkänd'}.")
    text = "\n".join(L)
    (HERE.parent / "reports" / f"{lg}_xg.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    run()
