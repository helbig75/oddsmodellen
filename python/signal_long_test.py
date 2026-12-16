"""Signalregeln, oförändrad, på äldre säsonger som aldrig använts för att välja den.

Kör:  python signal_long_test.py   -> ../reports/signaltest_lang.txt

Rättvis P = marknadssnittet (Avg/BbAv) utan marginal (power). Bästa odds = Max/BbMx.
CLV mäts mot två referenser: snittets stängning (finns från 2019/20) och
Pinnacles stängning utan marginal (alla säsonger, helt oberoende av snittet).
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from odds import power_fair
from step5_drift import LEAGUES, value_signals

HERE = Path(__file__).parent
SEASONS = ["1516", "1617", "1718", "1819", "1920", "2021", "2122", "2223", "2324", "2425"]
COLS = {"avg": ("Avg{}", "BbAv{}"), "best": ("Max{}", "BbMx{}"), "avgc": ("AvgC{}",), "psc": ("PSC{}",)}


def load():
    parts = []
    for lg in LEAGUES:
        for s in SEASONS:
            f = HERE / "data" / "raw" / f"{lg}_{s}.csv"
            if not f.exists():
                continue
            d = pd.read_csv(f, encoding="utf-8-sig", encoding_errors="replace", on_bad_lines="skip")
            d = d.dropna(subset=["HomeTeam", "FTHG", "FTAG"])
            out = pd.DataFrame({"season": s, "league": lg, "res": np.where(
                d["FTHG"] > d["FTAG"], 0, np.where(d["FTHG"] == d["FTAG"], 1, 2))}, index=d.index)
            for name, pats in COLS.items():
                for k, c in zip("hda", "HDA"):
                    col = next((p.format(c) for p in pats if p.format(c) in d.columns), None)
                    out[f"{name}_{k}"] = pd.to_numeric(d[col], errors="coerce") if col else np.nan
            parts.append(out)
    df = pd.concat(parts, ignore_index=True)
    need = [f"{n}_{k}" for n in ("avg", "best") for k in "hda"]
    df = df[df[need].notna().all(axis=1) & (df[need] > 1).all(axis=1)]
    return df.reset_index(drop=True)


def fair(df, name):
    a = df[[f"{name}_{k}" for k in "hda"]].to_numpy(float)
    ok = np.isfinite(a).all(axis=1) & (a > 1).all(axis=1)
    out = np.full(a.shape, np.nan)
    out[ok] = power_fair(a[ok])
    return out


def stat(x):
    x = x[np.isfinite(x)]
    if len(x) < 2:
        return f"{'–':>8}{'':>7}"
    return f"{x.mean():>8.1%}{x.std(ddof=1) / np.sqrt(len(x)):>7.1%}"


def run():
    df = load()
    p = fair(df, "avg")
    best = df[[f"best_{k}" for k in "hda"]].to_numpy(float)
    r = np.arange(len(df))
    lines = [f"Långt signaltest: {len(df)} matcher, säsonger 2015/16–2024/25, tio ligor.",
             "Varje värde följs av standardfelet.", ""]
    head = f"{'':<12}{'Spel':>6}{'CLV snitt':>15}{'CLV Pinnacle':>15}{'ROI':>15}"

    def block(title, haircut, groups):
        b = best * haircut
        pick, val = value_signals(p, b)
        odds = b[r, pick]
        clv_a = odds * fair(df, "avgc")[r, pick] - 1
        clv_p = odds * fair(df, "psc")[r, pick] - 1
        roi = np.where(df["res"].to_numpy() == pick, odds - 1, -1.0)
        lines.extend([title, head])
        for name, mask in groups(val, odds):
            lines.append(f"{name:<12}{mask.sum():>6}{stat(clv_a[mask])}{stat(clv_p[mask])}{stat(roi[mask])}")
        lines.append("")

    thr = lambda val, odds: [(f"värde ≥{t:.0%}", val >= t) for t in (0.01, 0.02, 0.05)]
    block("Bästa odds (Max):", 1.0, thr)
    block("Stresstest: 2 % sämre odds:", 0.98, thr)
    block("Stresstest: 4 % sämre odds:", 0.96, thr)
    block("Per säsong, värde ≥1 %:", 1.0, lambda v, o: [(s, (v >= .01) & (df["season"] == s).to_numpy()) for s in SEASONS])
    block("Per liga, värde ≥1 %:", 1.0, lambda v, o: [(g, (v >= .01) & (df["league"] == g).to_numpy()) for g in LEAGUES])
    block("Per oddsnivå, värde ≥1 %:", 1.0, lambda v, o: [
        (f"{lo}–{hi}", (v >= .01) & (o >= lo) & (o < hi)) for lo, hi in ((1, 2), (2, 3.5), (3.5, 6), (6, 100))])
    save_summary(df, p, best)
    return "\n".join(lines)


def save_summary(df, p, best):
    """Sammanfattningen som appen visar (CLV mot Pinnacles stängning, alla säsonger)."""
    r = np.arange(len(df))
    ref = fair(df, "psc")
    res = df["res"].to_numpy()
    out = {"seasons": "2015/16–2024/25", "matches": int(len(df)), "thresholds": []}
    for t in (0.01, 0.02, 0.05):
        pick, val = value_signals(p, best)
        odds = best[r, pick]
        clv = odds * ref[r, pick] - 1
        roi = np.where(res == pick, odds - 1, -1.0)
        k = val >= t
        c, q = clv[k & np.isfinite(clv)], roi[k]
        out["thresholds"].append({"threshold": t, "n": int(k.sum()), "clv": float(c.mean()),
                                  "se": float(c.std(ddof=1) / np.sqrt(len(c))), "roi": float(q.mean()),
                                  "roi_se": float(q.std(ddof=1) / np.sqrt(len(q)))})
    (HERE.parent / "reports" / "signaltest_lang.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    txt = run()
    (HERE.parent / "reports" / "signaltest_lang.txt").write_text(txt, encoding="utf-8")
    print(txt)
