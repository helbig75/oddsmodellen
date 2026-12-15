"""Tillför Elo något utöver marknadens öppningsodds?

Kör:  python market_test.py E0   -> ../reports/E0_marknad.txt

Öppningsoddsen är kända före avspark och får därför vara variabel (grundregel 2
förbjuder bara matchens stängningsodds). Modellerna tränas säsongsvis walk-forward
på matcher med odds. Om "marknad + Elo" inte slår "marknad" i log loss och CLV har
Elo ingen information som marknaden saknar, och då finns ingen edge.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from step3_model import LABELS, logloss
from step4_backtest import load, place_bets

HERE = Path(__file__).parent
VARIANTS = {
    "elo": ["elo_d"],
    "marknad": ["m_ha", "m_d"],
    "marknad+elo": ["m_ha", "m_d", "elo_d"],
}


def add_market(d):
    """Marknadens öppningssannolikheter som log-odds (H mot A, och oavgjort)."""
    d["m_ha"] = np.log(d["open_H"] / d["open_A"])
    d["m_d"] = np.log(d["open_D"] / (1 - d["open_D"]))
    return d


def walk_forward(d):
    test = d[d["season"] > d["season"].min()].copy()
    for s in sorted(test["season"].unique()):
        tr, idx = d[d["season"] < s], test.index[test["season"] == s]
        for name, cols in VARIANTS.items():
            m = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)).fit(tr[cols], tr["y"])
            test.loc[idx, [f"{name}_{l}" for l in LABELS]] = m.predict_proba(d.loc[idx, cols])[:, np.argsort(m.classes_)]
    return test


def run(lg):
    d = load(lg)
    d = d[d["played"] & d[["open_H", "close_H"]].notna().all(axis=1)].reset_index(drop=True)
    d = walk_forward(add_market(d))
    y = d["y"].to_numpy()
    lines = [f"{lg}: Tillför Elo något utöver öppningsoddsen? {len(d)} testmatcher, "
             f"säsong {d['season'].min()}–{d['season'].max()}, säsongsvis walk-forward.", "",
             f"{'Modell':<22}{'Log loss':>9}{'Spel 5 %':>10}{'ROI':>8}{'CLV':>8}{'±':>6}"]
    for name in list(VARIANTS) + ["open", "close"]:
        p = d[[f"{name}_{l}" for l in LABELS]].to_numpy(float)
        row = f"{'marknad ' + name if name in ('open', 'close') else name:<22}{logloss(p, y):>9.4f}"
        if name in VARIANTS:
            b = place_bets(d, name, 0.05)
            se = b["clv"].std(ddof=1) / np.sqrt(len(b)) if len(b) > 1 else np.nan
            row += f"{len(b):>10}{b['profit'].mean():>8.1%}{b['clv'].mean():>8.1%}{se:>6.1%}" if len(b) else f"{0:>10}"
        lines.append(row)
    m = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)).fit(d[VARIANTS["marknad+elo"]], d["y"])
    coef = m[-1].coef_[np.argsort(m[-1].classes_)]
    lines += ["", "Vikter i marknad+elo (standardiserade, rad = H/D/A):",
              *(f"  {l}: m_ha {c[0]:+.3f}  m_d {c[1]:+.3f}  elo_d {c[2]:+.3f}" for l, c in zip(LABELS, coef))]
    return "\n".join(lines)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lg = sys.argv[1] if len(sys.argv) > 1 else "E0"
    txt = run(lg)
    (HERE.parent / "reports" / f"{lg}_marknad.txt").write_text(txt, encoding="utf-8")
    print(txt)
