"""Steg 3 – modell.

Kör:  python step3_model.py E0
Läser data/<LIGA>_matches.csv + data/<LIGA>_features.csv
Skriver data/<LIGA>_predictions.csv och reports/<LIGA>_steg3.txt

Utvärdering säsong för säsong: modellen för säsong S tränas bara på säsonger
före S (aldrig slumpmässig uppdelning). Finare walk-forward kommer i steg 4.

Modeller
- bas:      andel H/D/A i träningsdatan
- poisson:  Poisson/Dixon-Coles-sannolikheterna från steg 2 direkt
- elo_lr:   baslinje, Elo-skillnad -> multinomial logistisk regression
- full_lr:  huvudmodell, alla 9 variabler -> multinomial logistisk regression
- lgbm:     utmanare, LightGBM med samma 9 variabler
- marknad:  öppnings- resp. stängningsodds, marginal borttagen proportionellt
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from lightgbm import LGBMClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from step2_features import FEATURES

HERE = Path(__file__).parent
LABELS = ["H", "D", "A"]


def outcome(hg, ag):
    return np.where(hg > ag, 0, np.where(hg == ag, 1, 2))


def market_probs(df, prefix):
    inv = 1 / df[[f"{prefix}_h", f"{prefix}_d", f"{prefix}_a"]].to_numpy(float)
    return inv / inv.sum(axis=1, keepdims=True)


def logloss(p, y):
    p = np.clip(p, 1e-12, 1)
    return float(-np.mean(np.log(p[np.arange(len(y)), y])))


def brier(p, y):
    onehot = np.eye(3)[y]
    return float(np.mean(np.sum((p - onehot) ** 2, axis=1)))


def make_models():
    return {
        "elo_lr": (["elo_d"], lambda: make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))),
        "full_lr": (FEATURES, lambda: make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))),
        "lgbm": (FEATURES, lambda: LGBMClassifier(n_estimators=200, learning_rate=0.02, num_leaves=7,
                                                  min_child_samples=50, subsample=0.8, subsample_freq=1,
                                                  colsample_bytree=0.8, reg_lambda=5.0, verbose=-1)),
    }


def season_walk_forward(data):
    """Prognoser för varje säsong utom den första, tränade på tidigare säsonger."""
    seasons = sorted(data["season"].unique())
    out = []
    for s in seasons[1:]:
        train = data[(data["season"] < s) & data["played"]]
        test = data[data["season"] == s].copy()
        assert train["date"].max() < test["date"].min(), "träningsdata efter testsäsongens start"
        y_tr = train["y"].to_numpy()
        freq = np.bincount(y_tr, minlength=3) / len(y_tr)
        test[["bas_H", "bas_D", "bas_A"]] = np.tile(freq, (len(test), 1))
        for name, (cols, build) in make_models().items():
            model = build().fit(train[cols], y_tr)
            p = model.predict_proba(test[cols])
            test[[f"{name}_{l}" for l in LABELS]] = p[:, np.argsort(model.classes_)]
        out.append(test)
    return pd.concat(out)


def run(lg):
    m = pd.read_csv(HERE / "data" / f"{lg}_matches.csv", parse_dates=["date"])
    f = pd.read_csv(HERE / "data" / f"{lg}_features.csv")
    data = m.merge(f, on="match_id", how="inner").sort_values(["date", "home"]).reset_index(drop=True)
    data["played"] = data["hg"].notna() & data["ag"].notna()
    data["y"] = -1
    data.loc[data["played"], "y"] = outcome(data.loc[data["played"], "hg"], data.loc[data["played"], "ag"])
    data[["poisson_H", "poisson_D", "poisson_A"]] = data[["p_pois_h", "p_pois_d", "p_pois_a"]].to_numpy()
    data[["open_H", "open_D", "open_A"]] = market_probs(data, "open")
    data[["close_H", "close_D", "close_A"]] = market_probs(data, "close")

    pred = season_walk_forward(data)
    for l in LABELS:                      # fair odds för huvudmodellen
        pred[f"fair_{l}"] = 1 / pred[f"full_lr_{l}"]

    keep = ["match_id", "season", "date", "home", "away", "y"] + \
        [f"{n}_{l}" for n in ["bas", "poisson", "elo_lr", "full_lr", "lgbm", "open", "close"] for l in LABELS] + \
        [f"fair_{l}" for l in LABELS]
    pred[keep].to_csv(HERE / "data" / f"{lg}_predictions.csv", index=False)

    played = pred[pred["played"]]
    y = played["y"].to_numpy()
    names = {"bas": "Basfrekvens", "poisson": "Poisson/Dixon-Coles", "elo_lr": "Baslinje: Elo -> LR",
             "full_lr": "Huvudmodell: alla variabler -> LR", "lgbm": "Utmanare: LightGBM",
             "open": "Marknad, öppningsodds", "close": "Marknad, stängningsodds"}
    rows = []
    for n, label in names.items():
        p = played[[f"{n}_{l}" for l in LABELS]].to_numpy()
        rows.append((label, logloss(p, y), brier(p, y)))

    per_season = pd.DataFrame({
        s: {"n": len(g), **{n: logloss(g[[f"{n}_{l}" for l in LABELS]].to_numpy(), g["y"].to_numpy())
                            for n in ["bas", "elo_lr", "full_lr", "lgbm", "open", "close"]}}
        for s, g in played.groupby("season")}).T

    lines = [f"Steg 3 – modell, {lg}",
             f"Testmatcher: {len(played)} spelade (säsong {played['season'].min()}–{played['season'].max()}), "
             f"tränat säsong för säsong på tidigare säsonger.", "",
             f"{'Modell':38s} {'Log loss':>9s} {'Brier':>7s}"]
    lines += [f"{a:38s} {b:9.4f} {c:7.4f}" for a, b, c in rows]
    lines += ["", "Log loss per testsäsong:", per_season.round(4).to_string(), ""]
    base = rows[0][1]
    lines.append("Godkänt-krav:")
    for label, ll, _ in rows[1:5]:
        lines.append(f"  {label}: {'lägre' if ll < base else 'INTE lägre'} log loss än basfrekvens "
                     f"({ll:.4f} vs {base:.4f})")
    sums = pred[[f"full_lr_{l}" for l in LABELS]].sum(axis=1)
    lines.append(f"  P(1)+P(X)+P(2) = 1 för alla rader: {bool(np.allclose(sums, 1))}")
    fut = pred[~pred["played"]]
    if len(fut):
        lines += ["", f"Kommande matcher ({len(fut)}), huvudmodell P och fair odds:"]
        for r in fut.head(20).itertuples():
            lines.append(f"  {r.date:%Y-%m-%d} {r.home} - {r.away}: "
                         f"P {r.full_lr_H:.2f}/{r.full_lr_D:.2f}/{r.full_lr_A:.2f}  "
                         f"fair {r.fair_H:.2f}/{r.fair_D:.2f}/{r.fair_A:.2f}")
    text = "\n".join(lines)
    (HERE.parent / "reports").mkdir(exist_ok=True)
    (HERE.parent / "reports" / f"{lg}_steg3.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else "E0")
