"""Test av värdesignalen för över/under 2,5 mål. Samma regel och mått som för 1X2.

Kör:  python totals_test.py   -> ../reports/totalstest.txt och totalstest.json

Allt känt före avspark: rättvis P = snittets öppningsodds (Avg) utan marginal (power).
Värde = bästa odds × rättvis P − 1 för sidan med störst värde.
CLV = bästa odds × rättvis P vid stängning (AvgC, power) − 1. Säsong 2019/20 och framåt
(tidigare saknas stängningsodds). Inget justeras efter resultatet: trösklarna är 1X2-appens.

Dessutom: tillför en Poisson-målmodell något utöver marknaden? (walk-forward per säsong)
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import poisson
from sklearn.linear_model import LogisticRegression

from odds import power_fair
from step1_data import tidy
from step2_features import build_features
from step5_drift import BUCKETS, LEAGUES

HERE = Path(__file__).parent
REPORTS = HERE.parent / "reports"
THRESHOLDS = [0.0, 0.01, 0.02]


def load(lg):
    """Alla säsonger ur de sparade råfilerna (inget nätanrop)."""
    parts = []
    for f in sorted((HERE / "data" / "raw").glob(f"{lg}_*.csv")):
        raw = pd.read_csv(f, encoding="utf-8-sig", encoding_errors="replace", on_bad_lines="skip")
        t = tidy(raw, f.stem.split("_")[1])
        kept = raw.dropna(subset=["HomeTeam", "AwayTeam"])
        for side, sign in (("over", ">"), ("under", "<")):   # ett enda bolag, för stresstestet
            col = f"B365{sign}2.5"
            t[f"one_{side}"] = pd.to_numeric(kept[col], errors="coerce").to_numpy() if col in kept else np.nan
        parts.append(t)
    df = pd.concat(parts, ignore_index=True).drop_duplicates(["date", "home", "away"])
    df = df.sort_values(["date", "home"]).reset_index(drop=True)
    df.insert(0, "match_id", lg + "_" + df["date"].dt.strftime("%Y%m%d") + "_" + df["home"] + "_" + df["away"])
    feats = build_features(df)
    df = df.merge(feats[["lam_h", "lam_a"]], left_on="match_id", right_index=True)
    df["league"] = lg
    return df


def clv_line(c, p):
    n = len(c)
    se = lambda x: x.std(ddof=1) / np.sqrt(n) if n > 1 else np.nan
    return {"n": int(n), "clv": float(c.mean()), "se": float(se(c)), "pos": float((c > 0).mean()),
            "roi": float(p.mean()), "roi_se": float(se(p))}


def stressed(po, pc, best, r, won_over):
    """Samma regel (≥1 %) med andra odds."""
    v = po * best - 1
    side = v.argmax(axis=1)
    k = v[r, side] >= 0.01
    odds = best[r, side]
    profit = np.where((side == 0) == won_over, odds - 1, -1.0)
    return clv_line((odds * pc[r, side] - 1)[k], profit[k])


def model_test(df):
    """Log loss på testsäsonger: marknaden ensam mot marknaden + Poisson (tränat bara bakåt)."""
    logit = lambda p: np.log(p / (1 - p))
    d = df.dropna(subset=["fair_over", "lam_h", "lam_a", "hg"]).copy()
    d["p_pois"] = np.clip(poisson.sf(2, d["lam_h"] + d["lam_a"]), 0.02, 0.98)
    X = np.column_stack([logit(d["fair_over"]), logit(d["p_pois"])])
    y, s = d["over"].to_numpy(int), d["season"].to_numpy()
    ll = lambda p, t: -(t * np.log(p) + (1 - t) * np.log(1 - p))
    rows = []
    for season in sorted(set(s))[2:]:
        tr, te = s < season, s == season
        m = LogisticRegression(max_iter=1000).fit(X[tr], y[tr])
        rows.append(np.column_stack([ll(d["fair_over"].to_numpy()[te], y[te]),
                                     ll(d["p_pois"].to_numpy()[te], y[te]),
                                     ll(m.predict_proba(X[te])[:, 1], y[te])]))
    L = np.vstack(rows)
    diff = L[:, 2] - L[:, 0]
    return {"n": len(L), "market": float(L[:, 0].mean()), "poisson": float(L[:, 1].mean()),
            "both": float(L[:, 2].mean()), "diff": float(diff.mean()),
            "diff_se": float(diff.std(ddof=1) / np.sqrt(len(L)))}


def run():
    df = pd.concat([load(lg) for lg in LEAGUES], ignore_index=True)
    cols = [f"{p}_{k}" for p in ("open", "close", "max") for k in ("over", "under")]
    df = df[df["hg"].notna() & df[cols].notna().all(axis=1) & (df[cols] > 1).all(axis=1)].copy()
    po = power_fair(df[["open_over", "open_under"]].to_numpy())
    pc = power_fair(df[["close_over", "close_under"]].to_numpy())
    best = df[["max_over", "max_under"]].to_numpy(float)
    df["fair_over"], df["over"] = po[:, 0], (df["hg"] + df["ag"] > 2.5).astype(int)
    r = np.arange(len(df))
    v = po * best - 1
    side = v.argmax(axis=1)                       # 0 = över, 1 = under
    val, odds = v[r, side], best[r, side]
    clv = odds * pc[r, side] - 1
    profit = np.where((side == 0) == (df["over"] == 1), odds - 1, -1.0)

    seasons = sorted(df["season"].unique())
    out = {"seasons": f"20{seasons[0][:2]}/{seasons[0][2:]}–20{seasons[-1][:2]}/{seasons[-1][2:]}",
           "matches": int(len(df)), "thresholds": [], "buckets": [], "by_season": [], "by_side": [], "by_league": []}
    mask = lambda t: val >= t if t > 0 else val > 0
    for t in THRESHOLDS:
        out["thresholds"].append({"threshold": t, **clv_line(clv[mask(t)], profit[mask(t)])})
    for lo, hi, name in BUCKETS:
        k = (val >= lo) & (val < hi)
        out["buckets"].append({"bucket": name, **clv_line(clv[k], profit[k])})
    k1 = mask(0.01)
    for key, groups, labels in (("by_season", df["season"].to_numpy(), seasons),
                                ("by_side", np.array(["över", "under"])[side], ["över", "under"]),
                                ("by_league", df["league"].to_numpy(), list(LEAGUES))):
        for g in labels:
            k = k1 & (groups == g)
            if k.sum():
                out[key].append({"name": g, **clv_line(clv[k], profit[k])})
    fair_close = pc[:, 0]
    out["calibration_market"] = [
        {"p": f"{lo:.0%}–{hi:.0%}", "n": int(k.sum()), "predicted": float(fair_close[k].mean()),
         "actual": float(df["over"].to_numpy()[k].mean())}
        for lo, hi in ((0, .4), (.4, .45), (.45, .5), (.5, .55), (.55, .6), (.6, 1))
        for k in [(df["fair_over"] >= lo).to_numpy() & (df["fair_over"] < hi).to_numpy()] if k.sum()]
    one = df[["one_over", "one_under"]].to_numpy(float)
    v1 = np.nan_to_num(po * one - 1, nan=-9.0)
    s1 = v1.argmax(axis=1)
    k = v1[r, s1] >= 0.01
    won = (s1 == 0) == (df["over"].to_numpy() == 1)
    out["stress"] = [
        {"name": "utan värde ≥10 %", **clv_line(clv[k1 & (val < 0.10)], profit[k1 & (val < 0.10)])},
        {"name": "oddsen −2 %", **stressed(po, pc, best * 0.98, r, won_over=df["over"].to_numpy() == 1)},
        {"name": "bara Bet365", **clv_line((one[r, s1] * pc[r, s1] - 1)[k], np.where(won, one[r, s1] - 1, -1.0)[k])}]
    out["model"] = model_test(df)
    return out


def text(o):
    row = lambda name, d: (f"{name:<11}{d['n']:>7}{d['clv']:>8.1%}{d['se']:>6.1%}{d['pos']:>7.0%}"
                           f"{d['roi']:>8.1%}{d['roi_se']:>6.1%}")
    head = f"{'':<11}{'Spel':>7}{'CLV':>8}{'±':>6}{'CLV>0':>7}{'ROI':>8}{'±':>6}"
    lines = ["Över/under 2,5 mål: test av värdesignalen på historiska matcher.",
             f"Säsonger {o['seasons']}, alla tio ligor, {o['matches']} matcher. ± = standardfel.", "",
             "Tröskel", head]
    lines += [row(f"{t['threshold']:.0%}", t) for t in o["thresholds"]]
    for title, key, name in (("Kalibrering per värdenivå", "buckets", "bucket"), ("Per säsong (≥1 %)", "by_season", "name"),
                             ("Per sida (≥1 %)", "by_side", "name"), ("Per liga (≥1 %)", "by_league", "name")):
        lines += ["", title, head] + [row(d[name], d) for d in o[key]]
    lines += ["", "Stresstest (regeln ≥1 %)", head] + [row(d["name"], d) for d in o["stress"]]
    lines += ["", "Stämmer marknadens chans för över? (grupp efter rättvis P vid öppning)",
              f"{'Grupp':<11}{'Matcher':>8}{'Rättvis':>9}{'Utfall':>8}"]
    lines += [f"{c['p']:<11}{c['n']:>8}{c['predicted']:>9.1%}{c['actual']:>8.1%}" for c in o["calibration_market"]]
    m = o["model"]
    lines += ["", f"Målmodell (Poisson), log loss på {m['n']} matcher (lägre är bättre):",
              f"  marknaden {m['market']:.4f}   Poisson ensam {m['poisson']:.4f}   marknad + Poisson {m['both']:.4f}",
              f"  skillnad av att lägga till Poisson: {m['diff']:+.5f} ± {m['diff_se']:.5f}"]
    return "\n".join(lines)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    res = run()
    (REPORTS / "totalstest.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    (REPORTS / "totalstest.txt").write_text(text(res), encoding="utf-8")
    print(text(res))
