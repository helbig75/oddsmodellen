"""Steg 2 – variabler (samma som appens engine()).

Kör:  python step2_features.py E0
Läser data/<LIGA>_matches.csv, skriver data/<LIGA>_features.csv

Regel: allt för en match räknas på matcher FÖRE matchdagen. Alla matcher
samma dag får sina variabler innan någon av dem uppdaterar tillstånden
(appen uppdaterar match för match, vilket kan läcka ligasnittet inom en dag).
"""
import math
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent
D0 = pd.Timestamp("2015-01-01")
HA, K, RHO = 55, 20, -0.06

FEATURES = ["elo_d", "pois_d", "form_pts", "form_gd", "form_sot",
            "rest", "short_rest", "congestion", "odds_move"]


def pois(l, k):
    return math.exp(-l) * l ** k / math.factorial(k)


def pois_probs(lh, la):
    a = [0.0, 0.0, 0.0]
    for i in range(11):
        for j in range(11):
            p = pois(lh, i) * pois(la, j)
            if i == 0 and j == 0:
                p *= 1 - lh * la * RHO
            elif i == 0 and j == 1:
                p *= 1 + lh * RHO
            elif i == 1 and j == 0:
                p *= 1 + la * RHO
            elif i == 1 and j == 1:
                p *= 1 - RHO
            a[0 if i > j else 1 if i == j else 2] += p
    s = sum(a)
    return [x / s for x in a]


def norm(o):
    p = [1 / x for x in o]
    s = sum(p)
    return [x / s for x in p]


class State:
    def __init__(self):
        self.E, self.AT, self.DF, self.S = {}, {}, {}, {}
        self.c, self.ha, self.seen = math.log(1.35), 0.25, 0

    def prep(self, t, d):
        if t not in self.S:
            late = self.seen > 300          # uppflyttat lag
            self.S[t] = {"g": [], "last": None, "ds": [], "mv": []}
            self.E[t] = 1430 if late else 1500
            self.AT[t] = -0.15 if late else 0.0
            self.DF[t] = 0.15 if late else 0.0
        s = self.S[t]
        if s["last"] is not None and d - s["last"] > 50:   # ny säsong: 20 % mot medel
            self.E[t] = 1500 + (self.E[t] - 1500) * 0.8
            self.AT[t] *= 0.8
            self.DF[t] *= 0.8

    def form(self, t):
        g = self.S[t]["g"][-6:]
        if len(g) < 3:
            return [0.0, 0.0, 0.0]
        n = len(g)
        return [sum(x[0] for x in g) / n, sum(x[1] for x in g) / n, sum(x[2] for x in g) / n]

    def rest(self, t, d):
        last = self.S[t]["last"]
        return 7 if last is None else min(14, d - last)

    def cong(self, t, d):
        return sum(1 for x in self.S[t]["ds"] if 0 < d - x <= 21)

    def move(self, t):
        a = self.S[t]["mv"][-6:]
        return 0.0 if len(a) < 2 else sum(a) / len(a)

    def features(self, h, a, d):
        elo_d = self.E[h] + HA - self.E[a]
        lh = math.exp(self.c + self.ha + self.AT[h] + self.DF[a])
        la = math.exp(self.c + self.AT[a] + self.DF[h])
        pp = pois_probs(lh, la)
        fh, fa = self.form(h), self.form(a)
        rh, ra = self.rest(h, d), self.rest(a, d)
        return {
            "elo_d": elo_d / 100, "pois_d": pp[0] - pp[2],
            "form_pts": (fh[0] - fa[0]) / 3, "form_gd": fh[1] - fa[1], "form_sot": (fh[2] - fa[2]) / 3,
            "rest": (rh - ra) / 7, "short_rest": int(rh <= 3) - int(ra <= 3),
            "congestion": (self.cong(h, d) - self.cong(a, d)) / 2,
            "odds_move": (self.move(h) - self.move(a)) * 20,
            "p_pois_h": pp[0], "p_pois_d": pp[1], "p_pois_a": pp[2], "lam_h": lh, "lam_a": la,
        }

    def update(self, m, d, f):
        h, a, hg, ag = m.home, m.away, int(m.hg), int(m.ag)
        s = 1 if hg > ag else 0.5 if hg == ag else 0
        gd = abs(hg - ag)
        mult = 1 if gd <= 1 else 1.5 if gd == 2 else (11 + gd) / 8
        ex = 1 / (1 + 10 ** (-f["elo_d"] * 100 / 400))
        dl = K * mult * (s - ex)
        self.E[h] += dl
        self.E[a] -= dl
        eh, ea, lr = hg - f["lam_h"], ag - f["lam_a"], 0.035
        self.AT[h] += lr * eh; self.DF[a] += lr * eh
        self.AT[a] += lr * ea; self.DF[h] += lr * ea
        self.c += 0.002 * (eh + ea)
        self.ha += 0.002 * (eh - ea)
        hs = 0 if pd.isna(m.hst) else m.hst
        as_ = 0 if pd.isna(m.ast) else m.ast
        self.S[h]["g"].append((3 if s == 1 else 1 if s else 0, hg - ag, hs - as_))
        self.S[a]["g"].append((3 if s == 0 else 1 if s == 0.5 else 0, ag - hg, as_ - hs))
        for t in (h, a):
            self.S[t]["last"] = d
            self.S[t]["ds"].append(d)
        o = [m.open_h, m.open_d, m.open_a]
        c = [m.close_h, m.close_d, m.close_a]
        if not any(pd.isna(x) for x in o + c):     # rörelsen blir känd först efter matchen
            po, pc = norm(o), norm(c)
            self.S[h]["mv"].append(pc[0] - po[0])
            self.S[a]["mv"].append(pc[2] - po[2])
        self.seen += 1


def build_features(df):
    """En rad per match med variabler räknade på matcher före matchdagen."""
    df = df.sort_values(["date", "home"]).reset_index(drop=True)
    st, rows = State(), []
    for date, day in df.groupby("date", sort=True):
        d = (date - D0).days
        todays = []
        for m in day.itertuples():
            st.prep(m.home, d)
            st.prep(m.away, d)
            f = st.features(m.home, m.away, d)
            rows.append({"match_id": m.match_id, **f})
            todays.append((m, f))
        for m, f in todays:                 # uppdatera först när hela dagen har variabler
            if not (pd.isna(m.hg) or pd.isna(m.ag)):
                st.update(m, d, f)
    return pd.DataFrame(rows).set_index("match_id")


if __name__ == "__main__":
    lg = sys.argv[1] if len(sys.argv) > 1 else "E0"
    df = pd.read_csv(HERE / "data" / f"{lg}_matches.csv", parse_dates=["date"])
    feats = build_features(df)
    feats.to_csv(HERE / "data" / f"{lg}_features.csv")
    print(f"{lg}: {len(feats)} matcher med variabler -> data/{lg}_features.csv")
    print(feats[FEATURES].describe().round(3).to_string())
