"""Hjälper xG (HxG/AxG i football-datas filer för 2026/27)? Test i alla tio ligor.

Kör:  python xg_var_test.py            (båda delarna, några minuter)
      python xg_var_test.py detalj     (bara del A)
      python xg_var_test.py huvud      (bara del B)
Skriver ../reports/xg_variabel.txt. Ändrar ingen data och ingen modell.

Del A – detaljmodellen (props.py): lagets styrkor för mål, skott och skott på mål uppdateras
  med en blandning  (1 − w) × verkligt antal + w × xG (omräknat till samma snittnivå)
  i stället för bara det verkliga antalet. w = 0 är dagens modell. Facit är alltid det verkliga antalet.
Del B – huvudmodellen (samma som steg 4): logistisk regression på de nio variablerna, med och utan
  xG-variabler. Omträning inför varje matchdag på allt som spelats före dagen (alla ligor ihop),
  spel mot öppningsodds vid 5 % edge, CLV mot stängningsodds.

Inget läckage: xG från en match används först dagen efter (del B) respektive efter matchen (del A).
xG finns bara för 2026/27. Äldre matcher får xG-variabeln 0 (saknas) och lär inte modellen något om xG.
"""
import json
import sys
from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd

import props
from props import KEYS, Ratings, loglik, obs

HERE = Path(__file__).parent
RAW = HERE / "data" / "raw"
SEASON = "2627"
LGS = ["E0", "SP1", "I1", "D1", "F1", "P1", "N1", "B1", "T1", "E1"]
WS = [0.0, 0.25, 0.5, 0.75, 1.0]
MULT = [1.0, 2.0, 3.0]            # xG brusar mindre än mål, så snabbare inlärning prövas också
MINX = 30                         # matcher med xG i ligan innan något mäts eller blandas
XKEYS = ["g", "s", "t"]
MIN_TEAM = 3                      # lagets matcher med xG innan variabeln är aktiv (som formvariablerna)
TEST_FROM = pd.Timestamp("2026-10-01")
XG_VARS = ["xg_form", "xg_sasong"]


def raw_xg(lg):
    """xG per match ur säsongsfilen: date, home, away, xh, xa."""
    d = pd.read_csv(RAW / f"{lg}_{SEASON}.csv", encoding="utf-8-sig", encoding_errors="replace", on_bad_lines="skip")
    d = d[d["HomeTeam"].notna() & d["AwayTeam"].notna()]
    return pd.DataFrame({"date": pd.to_datetime(d["Date"], dayfirst=True, errors="coerce", format="mixed"),
                         "home": d["HomeTeam"], "away": d["AwayTeam"],
                         "xh": pd.to_numeric(d["HxG"], errors="coerce"),
                         "xa": pd.to_numeric(d["AxG"], errors="coerce")}).dropna()


# ---------- Del A: detaljmodellen ----------

def walk_blend(df, alpha, w):
    idx = [KEYS.index(k) for k in XKEYS]
    R, out, nx = Ratings(alpha), [], 0
    cum = np.zeros((len(idx), 2))                      # summa verkligt antal, summa xG (bara tidigare matcher)
    for mid, row in enumerate(df.itertuples(index=False)):
        R.new_season(row.season)
        p = R.predict(row.home, row.away)
        oh, oa = obs(row)
        hasx = not np.isnan(row.xh)
        if p is not None and hasx and nx >= MINX:
            out.append((mid, p[0][idx], oh[idx]))
            out.append((mid, p[1][idx], oa[idx]))
        uh, ua = oh.copy(), oa.copy()
        if hasx:
            ok = ~(np.isnan(oh[idx]) | np.isnan(oa[idx]))
            if nx >= MINX and w > 0:
                for j, i in enumerate(idx):
                    if ok[j]:
                        sc = cum[j, 0] / cum[j, 1]
                        uh[i] = (1 - w) * oh[i] + w * row.xh * sc
                        ua[i] = (1 - w) * oa[i] + w * row.xa * sc
            cum[ok, 0] += (oh[idx] + oa[idx])[ok]
            cum[ok, 1] += row.xh + row.xa
            nx += 1
        R.update(row.home, row.away, uh, ua)
    return out


def part_a(w_out):
    par = json.loads(props.PARAMS.read_text(encoding="utf-8"))["params"]
    alpha = np.array([[par[k]["alpha"] * m for m in MULT] for k in KEYS])
    res = {}                                           # w -> (matchnyckel, lam[n, 3, mult], utfall[n, 3])
    for w in WS:
        mids, lam, o = [], [], []
        for li, lg in enumerate(LGS):
            df = props.load(lg).merge(raw_xg(lg), on=["date", "home", "away"], how="left")
            for mid, l, ob in walk_blend(df, alpha, w):
                mids.append(li * 100000 + mid); lam.append(l); o.append(ob)
        res[w] = (np.array(mids), np.array(lam), np.array(o))
    mids, _, o = res[0.0]
    w_out("DEL A – DETALJMODELLEN (lagets mål, skott, skott på mål)")
    w_out(f"Mätt på {len(o) // 2} matcher ({len(o)} lagrader) 2026/27, från match {MINX + 1} i varje liga.")
    w_out("Fel = snittet av |verkligt antal − väntat antal|. Lägre är bättre. w = hur mycket xG som blandas in.")
    w_out("Skillnad mot dagens modell med ±2 standardfel. Är skillnaden mindre än ±-talet går den inte att skilja från slump.")
    best = {}
    for j, k in enumerate(XKEYS):
        r = par[k]["r"]
        good = ~np.isnan(o[:, j])
        base_ae = np.abs(o[good, j] - res[0.0][1][good, j, 0])
        base_ll = -loglik(res[0.0][1][good, j, 0], o[good, j], r)
        w_out("")
        w_out(f"{props.STATS[k][2]} (dagens alpha {par[k]['alpha']}):  fel {base_ae.mean():.4f}   log loss {base_ll.mean():.4f}")
        w_out(f"  {'w':>5s} {'inlärn.':>8s} {'fel':>8s} {'skillnad':>9s} {'±2SE':>7s} {'log loss':>9s} {'skillnad':>9s} {'±2SE':>7s}")
        for w in WS:
            for mi, m in enumerate(MULT):
                if w == 0 and mi == 0:
                    continue
                L = res[w][1][good, j, mi]
                d_ae = np.abs(o[good, j] - L) - base_ae
                d_ll = -loglik(L, o[good, j], r) - base_ll
                g = pd.DataFrame({"m": mids[good], "a": d_ae, "l": d_ll}).groupby("m").mean()   # lagen i en match hör ihop
                se = g.std(ddof=1) / np.sqrt(len(g))
                w_out(f"  {w:5.2f} {'x' + str(int(m)):>8s} {base_ae.mean() + d_ae.mean():8.4f} {d_ae.mean():+9.4f} {2 * se['a']:7.4f}"
                      f" {base_ll.mean() + d_ll.mean():9.4f} {d_ll.mean():+9.4f} {2 * se['l']:7.4f}")
                if w > 0 and (k not in best or d_ll.mean() < best[k][0]):
                    best[k] = (d_ll.mean(), 2 * se["l"], d_ae.mean(), 2 * se["a"], w, m)
    w_out("")
    for k in XKEYS:
        dl, sl, da, sa, w, m = best[k]
        verdict = "säkert bättre" if dl + sl < 0 else "säkert sämre" if dl - sl > 0 else "ingen säker skillnad"
        w_out(f"Bästa xG-variant {props.STATS[k][2]}: w {w}, inlärning x{int(m)}: log loss {dl:+.4f} ±{sl:.4f}, fel {da:+.4f} ±{sa:.4f} -> {verdict}"
              " (bäst av 12 prövade, alltså gynnsamt räknat)")
    return best


# ---------- Del B: huvudmodellen ----------

def xg_features(lg):
    """xG-variabler (hemma − borta) per match, räknade på matcher FÖRE matchdagen."""
    x = raw_xg(lg).sort_values(["date", "home"])
    hist, rows = {}, []

    def val(t):
        h = hist.get(t, [])
        if len(h) < MIN_TEAM:
            return None
        return sum(h[-6:]) / len(h[-6:]), sum(h) / len(h)

    for date, day in x.groupby("date", sort=True):
        for m in day.itertuples():
            a, b = val(m.home), val(m.away)
            act = a is not None and b is not None
            rows.append({"date": date, "home": m.home, "away": m.away, "xg_aktiv": int(act),
                         "xg_form": a[0] - b[0] if act else 0.0, "xg_sasong": a[1] - b[1] if act else 0.0})
        for m in day.itertuples():                     # uppdatera först när hela dagen har variabler
            hist.setdefault(m.home, []).append(m.xh - m.xa)
            hist.setdefault(m.away, []).append(m.xa - m.xh)
    return pd.DataFrame(rows)


def part_b(w_out):
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    from step2_features import FEATURES
    from step3_model import LABELS, logloss
    from step4_backtest import kelly, load, place_bets, summary

    parts = []
    for lg in LGS:
        d = load(lg)
        d["lg"] = lg
        d = d.merge(xg_features(lg), on=["date", "home", "away"], how="left")
        miss = int((d["season"].astype(str) == SEASON).sum() - d["xg_aktiv"].notna().sum())
        if miss:
            print(f"{lg}: {miss} matcher 2026/27 utan xG-rad (lagnamn/datum)")
        parts.append(d)
    data = pd.concat(parts, ignore_index=True)
    data[XG_VARS + ["xg_aktiv"]] = data[XG_VARS + ["xg_aktiv"]].fillna(0.0)
    data = data[data["season"].astype(int) >= 1617].reset_index(drop=True)
    variants = {"utan xG": FEATURES, "+xg_form": FEATURES + ["xg_form"], "+xg_sasong": FEATURES + ["xg_sasong"],
                "+båda": FEATURES + XG_VARS}
    has_odds = data[["open_h", "open_d", "open_a", "close_h", "close_d", "close_a"]].notna().all(axis=1)
    test = data[(data["season"].astype(str) == SEASON) & data["played"] & has_odds & (data["xg_aktiv"] == 1)
                & (data["date"] >= TEST_FROM)].copy()
    days = sorted(test["date"].unique())
    print(f"Del B: {len(test)} matcher, {len(days)} matchdagar, omträning varje dag …")
    for day, idx in test.groupby("date").groups.items():
        train = data[(data["date"] < day) & data["played"]]
        for name, cols in variants.items():
            m = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)).fit(train[cols], train["y"].to_numpy())
            test.loc[idx, [f"{name}_{l}" for l in LABELS]] = m.predict_proba(test.loc[idx, cols])[:, np.argsort(m.classes_)]
    y = test["y"].to_numpy()
    P = lambda n, t=test: t[[f"{n}_{l}" for l in LABELS]].to_numpy(float)
    ll_row = lambda n: -np.log(np.clip(P(n)[np.arange(len(y)), y], 1e-12, 1))
    n_tr = int(((data["date"] < days[0]) & (data["xg_aktiv"] == 1)).sum())
    w_out("DEL B – HUVUDMODELLEN (1X2)")
    w_out(f"Mätt på {len(test)} matcher {days[0]:%Y-%m-%d} – {days[-1]:%Y-%m-%d} där båda lagen har minst {MIN_TEAM} matcher med xG.")
    w_out(f"Modellen tränas om inför varje matchdag. Första testdagen fanns {n_tr} tidigare matcher med xG att lära av.")
    w_out("xg_form = snitt (xG för − xG mot) senaste 6, xg_sasong = samma sak hela säsongen hittills. Hemma − borta.")
    w_out("")
    w_out(f"{'Variant':12s} {'Log loss':>9s} {'skillnad':>9s} {'±2SE':>7s} {'Spel 5%':>8s} {'ROI':>7s} {'CLV':>7s} {'±2SE':>6s}")
    base, tot = ll_row("utan xG"), {}
    for name in variants:
        d = ll_row(name) - base
        s = summary(kelly(place_bets(test, name, 0.05)))
        tot[name] = (d.mean(), 2 * d.std(ddof=1) / np.sqrt(len(d)), s)
        w_out(f"{name:12s} {ll_row(name).mean():9.4f} {d.mean():+9.4f} {tot[name][1]:7.4f} {s['n']:8d} {s['roi']:7.1%} {s['clv']:7.1%} {2 * s['clv_se']:6.1%}")
    for name in ("open", "close"):
        w_out(f"{'marknad ' + name:12s} {logloss(P(name), y):9.4f}")
    w_out("")
    w_out("Per liga (log loss, skillnad mot utan xG; minus = xG hjälper. CLV vid 5 % edge):")
    w_out(f"{'Liga':5s} {'matcher':>7s} {'utan xG':>8s} " + " ".join(f"{n:>10s}" for n in list(variants)[1:])
          + f" {'CLV utan':>9s} " + " ".join(f"{'CLV ' + n:>14s}" for n in list(variants)[1:]))
    wins = {n: [0, 0] for n in list(variants)[1:]}
    for lg in LGS:
        t = test[test["lg"] == lg]
        yy = t["y"].to_numpy()
        ll = {n: logloss(P(n, t), yy) for n in variants}
        clv = {n: summary(kelly(place_bets(t, n, 0.05)))["clv"] for n in variants}
        for n in wins:
            wins[n][0] += ll[n] < ll["utan xG"]
            wins[n][1] += clv[n] > clv["utan xG"]
        w_out(f"{lg:5s} {len(t):7d} {ll['utan xG']:8.4f} " + " ".join(f"{ll[n] - ll['utan xG']:+10.4f}" for n in wins)
              + f" {clv['utan xG']:9.1%} " + " ".join(f"{clv[n]:14.1%}" for n in wins))
    w_out("")
    for n in wins:
        w_out(f"{n}: bättre log loss i {wins[n][0]} av {len(LGS)} ligor, bättre CLV i {wins[n][1]} av {len(LGS)}.")
    return tot, wins


def main():
    what = sys.argv[1] if len(sys.argv) > 1 else "allt"
    L = [f"xG-test, alla tio ligor. Skrivet {datetime.now():%Y-%m-%d %H:%M}.",
         "xG = HxG/AxG i football-data.co.uk:s filer, finns bara för 2026/27.", ""]
    cov = []
    for lg in LGS:
        x = raw_xg(lg)
        cov.append(f"{lg} {len(x)}")
    L += ["Matcher med xG per liga: " + ", ".join(cov) + f". Totalt {sum(int(c.split()[1]) for c in cov)}.", ""]
    if what in ("allt", "detalj"):
        part_a(L.append)
        L.append("")
    if what in ("allt", "huvud"):
        part_b(L.append)
    text = "\n".join(L)
    name = "xg_variabel.txt" if what == "allt" else f"xg_variabel_{what}.txt"
    (HERE.parent / "reports" / name).write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
