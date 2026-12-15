"""Steg 4 – kalibrering och backtest.

Kör:  python step4_backtest.py E0
Läser data/<LIGA>_matches.csv + data/<LIGA>_features.csv
Skriver data/<LIGA>_wf_predictions.csv, data/<LIGA>_bets.csv och reports/<LIGA>_steg4.txt

Walk-forward per matchdag: modellen för dag D tränas bara på matcher spelade
före D (samma säsonger som i steg 3, start 2016/17).
Spelregel: välj det utfall i matchen som har störst edge = P × öppningsodds − 1
och spela om edge > tröskel. Ett spel per match.
CLV = taget odds (öppning) × stängningssannolikhet (marginal borttagen) − 1.
Insats: platt 1 enhet, eller kvarts-Kelly med tak 2 % av kassan.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from step3_model import LABELS, brier, logloss, make_models, market_probs, outcome

HERE = Path(__file__).parent
MODELS = ["poisson", "elo_lr", "full_lr"]
THRESHOLDS = [0.0, 0.025, 0.05, 0.10]
MAIN, MAIN_T = "full_lr", 0.05


def load(lg):
    m = pd.read_csv(HERE / "data" / f"{lg}_matches.csv", parse_dates=["date"])
    f = pd.read_csv(HERE / "data" / f"{lg}_features.csv")
    d = m.merge(f, on="match_id").sort_values(["date", "home"]).reset_index(drop=True)
    d["played"] = d["hg"].notna() & d["ag"].notna()
    d["y"] = -1
    d.loc[d["played"], "y"] = outcome(d.loc[d["played"], "hg"], d.loc[d["played"], "ag"])
    d[["poisson_H", "poisson_D", "poisson_A"]] = d[["p_pois_h", "p_pois_d", "p_pois_a"]].to_numpy()
    d[["open_H", "open_D", "open_A"]] = market_probs(d, "open")
    d[["close_H", "close_D", "close_A"]] = market_probs(d, "close")
    return d


def daily_walk_forward(data, first_season):
    """Tränar om LR-modellerna inför varje matchdag på allt som spelats före den dagen."""
    models = {k: v for k, v in make_models().items() if k in MODELS}
    test = data[data["season"] >= first_season].copy()
    for day, idx in test.groupby("date").groups.items():
        train = data[(data["date"] < day) & data["played"]]
        for name, (cols, build) in models.items():
            model = build().fit(train[cols], train["y"].to_numpy())
            p = model.predict_proba(test.loc[idx, cols])
            test.loc[idx, [f"{name}_{l}" for l in LABELS]] = p[:, np.argsort(model.classes_)]
    return test


def calibration(p, y, bins=10):
    """Alla tre utfallen slås ihop: förutsagd P mot verklig andel, 10 lika breda hinkar."""
    probs = p.ravel()
    hits = np.eye(3)[y].ravel()
    b = np.minimum((probs * bins).astype(int), bins - 1)
    rows = [(f"{i / bins:.1f}–{(i + 1) / bins:.1f}", int((b == i).sum()),
             probs[b == i].mean(), hits[b == i].mean()) for i in range(bins) if (b == i).any()]
    ece = sum(n * abs(pm - hm) for _, n, pm, hm in rows) / len(probs)
    return rows, ece


def place_bets(df, model, threshold):
    """Ett spel per match på utfallet med störst edge mot öppningsoddsen."""
    p = df[[f"{model}_{l}" for l in LABELS]].to_numpy(float)
    odds = df[["open_h", "open_d", "open_a"]].to_numpy(float)
    close_p = df[["close_H", "close_D", "close_A"]].to_numpy(float)
    edge = p * odds - 1
    pick = edge.argmax(axis=1)
    r = np.arange(len(df))
    bets = pd.DataFrame({"date": df["date"].to_numpy(), "match_id": df["match_id"].to_numpy(),
                         "pick": np.array(LABELS)[pick], "p": p[r, pick], "odds": odds[r, pick],
                         "close_p": close_p[r, pick], "edge": edge[r, pick],
                         "won": df["y"].to_numpy() == pick})
    bets = bets[bets["edge"] > threshold].reset_index(drop=True)
    bets["clv"] = bets["odds"] * bets["close_p"] - 1
    bets["profit"] = np.where(bets["won"], bets["odds"] - 1, -1.0)
    return bets


def kelly(bets, fraction=0.25, cap=0.02):
    """Kvarts-Kelly med tak. Insatsen räknas på kassan vid dagens början."""
    bets = bets.copy()
    f = np.minimum(fraction * bets["edge"] / (bets["odds"] - 1), cap)
    bank, stakes, banks = 1.0, [], []
    for day, g in bets.groupby("date", sort=True):
        s = f[g.index] * bank
        stakes.append(s)
        bank += float((s * g["profit"]).sum())
        banks.append(pd.Series(bank, index=g.index))
    bets["k_stake"] = pd.concat(stakes) if stakes else 0.0
    bets["k_bank"] = pd.concat(banks) if banks else 1.0
    return bets


def max_drawdown(series):
    s = np.asarray(series, float)
    peak = np.maximum.accumulate(s)
    return float((peak - s).max()) if len(s) else 0.0


def summary(bets):
    n = len(bets)
    if n == 0:
        return dict(n=0, roi=np.nan, clv=np.nan, clv_se=np.nan, pos_clv=np.nan, dd=np.nan,
                    k_bank=1.0, k_dd=np.nan)
    cum = np.concatenate([[0.0], bets["profit"].cumsum().to_numpy()])
    bank = np.concatenate([[1.0], bets["k_bank"].to_numpy()])
    peak = np.maximum.accumulate(bank)
    return dict(n=n, roi=bets["profit"].mean(), clv=bets["clv"].mean(),
                clv_se=bets["clv"].std(ddof=1) / np.sqrt(n) if n > 1 else np.nan,
                pos_clv=(bets["clv"] > 0).mean(), dd=max_drawdown(cum),
                k_bank=bank[-1], k_dd=float(((peak - bank) / peak).max()))


def run(lg):
    data = load(lg)
    first = sorted(data["season"].unique())[1]
    print(f"Walk-forward per matchdag från säsong {first} … (tar någon minut)")
    wf = daily_walk_forward(data, first)
    keep = ["match_id", "season", "date", "home", "away", "y", "odds_src", "open_h", "open_d", "open_a"] + \
        [f"{n}_{l}" for n in MODELS + ["open", "close"] for l in LABELS]
    wf[keep].to_csv(HERE / "data" / f"{lg}_wf_predictions.csv", index=False)

    played = wf[wf["played"]].reset_index(drop=True)
    y = played["y"].to_numpy()
    names = {"poisson": "Poisson/Dixon-Coles", "elo_lr": "Elo -> LR", "full_lr": "Huvudmodell: alla -> LR",
             "open": "Marknad, öppningsodds", "close": "Marknad, stängningsodds"}
    L = [f"Steg 4 – kalibrering och backtest, {lg}",
         f"Testmatcher: {len(played)} spelade, säsong {played['season'].min()}–{played['season'].max()}. "
         f"Modellerna tränas om inför varje matchdag på allt som spelats före den dagen.", "",
         f"{'Modell':28s} {'Log loss':>9s} {'Brier':>7s} {'ECE':>6s}"]
    calib = {}
    for n, label in names.items():
        p = played[[f"{n}_{l}" for l in LABELS]].to_numpy(float)
        calib[n], ece = calibration(p, y)
        L.append(f"{label:28s} {logloss(p, y):9.4f} {brier(p, y):7.4f} {ece:6.4f}")
    L += ["(ECE = genomsnittligt avstånd mellan förutsagd P och verklig andel, lägre är bättre.)", "",
          f"Kalibreringskurva, huvudmodellen (H, X och 2 ihop, {3 * len(played)} sannolikheter):",
          f"  {'Hink':9s} {'Antal':>6s} {'Snitt-P':>8s} {'Utfall':>7s}"]
    L += [f"  {h:9s} {k:6d} {pm:8.3f} {hm:7.3f}" for h, k, pm, hm in calib[MAIN]]

    L += ["", "Backtest mot öppningsodds (ett spel per match, utfallet med störst edge):",
          f"  {'Modell':10s} {'Tröskel':>7s} {'Spel':>5s} {'ROI':>7s} {'CLV':>7s} {'±2SE':>6s} "
          f"{'CLV>0':>6s} {'MaxDD':>6s} {'Kelly-kassa':>11s} {'K-DD':>6s}"]
    results = {}
    for n in MODELS:
        for t in THRESHOLDS:
            b = kelly(place_bets(played, n, t))
            s = results[(n, t)] = summary(b)
            if (n, t) == (MAIN, MAIN_T):
                b.to_csv(HERE / "data" / f"{lg}_bets.csv", index=False)
                main_bets = b
            if s["n"]:
                L.append(f"  {n:10s} {t:7.1%} {s['n']:5d} {s['roi']:7.1%} {s['clv']:7.1%} {2 * s['clv_se']:6.1%} "
                         f"{s['pos_clv']:6.0%} {s['dd']:6.1f} {s['k_bank']:11.2f} {s['k_dd']:6.0%}")
    L += ["  ROI och CLV per spel med platt insats. MaxDD = största nedgång i enheter (platt).",
          "  Kelly-kassa = slutkassa när startkassan är 1,00 (kvarts-Kelly, tak 2 %). K-DD = största nedgång i %."]

    per = main_bets.assign(season=pd.to_datetime(main_bets["date"]).map(
        lambda d: (d.year % 100) * 100 + (d.year + 1) % 100 if d.month >= 7 else ((d.year - 1) % 100) * 100 + d.year % 100))
    L += ["", f"Huvudmodellen vid {MAIN_T:.0%} tröskel, per säsong:",
          f"  {'Säsong':6s} {'Spel':>5s} {'ROI':>7s} {'CLV':>7s}"]
    for s, g in per.groupby("season"):
        L.append(f"  {s:6d} {len(g):5d} {g['profit'].mean():7.1%} {g['clv'].mean():7.1%}")
    src = played.set_index("match_id").loc[main_bets["match_id"], "odds_src"].to_numpy()
    for k in ["pinnacle", "avg"]:
        g = main_bets[src == k]
        if len(g):
            L.append(f"  Oddskälla {k:8s}: {len(g):4d} spel, ROI {g['profit'].mean():6.1%}, CLV {g['clv'].mean():6.1%}")

    s = results[(MAIN, MAIN_T)]
    ok = s["n"] >= 300 and s["clv"] > 0
    L += ["", "Godkänt-krav (minst 300 spel och positivt snitt-CLV):",
          f"  Huvudmodellen vid {MAIN_T:.0%} tröskel: {s['n']} spel, CLV {s["clv"]:.1%} -> "
          f"{'GODKÄND' if ok else 'INTE godkänd'}"]
    any_ok = [k for k, v in results.items() if v["n"] >= 300 and v["clv"] > 0]
    L.append(f"  Någon modell/tröskel godkänd: {'ja: ' + str(any_ok) if any_ok else 'nej'}")
    L.append(f"  Slår modellen stängningsoddsen? {'Ja' if ok else 'Nej'}.")

    text = "\n".join(L)
    (HERE.parent / "reports").mkdir(exist_ok=True)
    (HERE.parent / "reports" / f"{lg}_steg4.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else "E0")
