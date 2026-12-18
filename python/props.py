"""EXPERIMENT: lagets egna hörnor, kort, frisparkar, skott och mål.

Statistikmodell utan odds. För varje lag och match räknas ett förväntat antal:
    väntat = ligans snitt (hemma/borta) x lagets styrka x motståndarens svaghet
Styrkorna uppdateras efter varje match (grundregel 1: bara matcher före avspark).
Spridningen följer en negativ binomialfördelning (Poisson när r saknas).

Kör:
    python props.py test    -> trimmar parametrar på matcher före 2022-07-01, testar på resten,
                               skriver props_params.json och ../reports/props_test.txt
    python props.py         -> prognos för kommande matcher + facit, skriver ../web/props.json/.js

Kostar inga krediter: läser bara data/raw (football-data.co.uk) som step5 redan hämtar.
Oddsen finns inte i någon gratis källa, så värdet räknas i appen på odds som matas in för hand.
"""
import json
import math
import sys
import warnings
from datetime import datetime, timedelta
from pathlib import Path

import numpy as np
import pandas as pd

import niva

HERE = Path(__file__).parent
RAW = HERE / "data" / "raw"
WEB = HERE.parent / "web"
REPORTS = HERE.parent / "reports"
PARAMS = HERE / "props_params.json"
LOG = HERE / "data" / "props_log.csv"
ODDS = HERE / "data" / "props_odds.csv"       # Pinnacles hörnodds per lag (props_odds.py)

LEAGUES = {"E0": "Premier League", "E1": "Championship", "SP1": "La Liga", "I1": "Serie A",
           "D1": "Bundesliga", "F1": "Ligue 1", "P1": "Primeira Liga", "N1": "Eredivisie",
           "B1": "Jupiler Pro League", "T1": "Süper Lig"}
# nyckel: (hemmakolumn, bortakolumn, namn, linjer som testas)
STATS = {
    "c": ("HC", "AC", "Hörnor", [2.5, 3.5, 4.5, 5.5, 6.5]),
    "y": ("HY", "AY", "Gula kort", [0.5, 1.5, 2.5, 3.5]),
    "r": ("HR", "AR", "Röda kort", [0.5]),
    "f": ("HF", "AF", "Fouls", [8.5, 10.5, 12.5, 14.5]),
    "s": ("HS", "AS", "Skott", [8.5, 10.5, 12.5, 14.5, 16.5]),
    "t": ("HST", "AST", "Skott på mål", [2.5, 3.5, 4.5, 5.5]),
    "g": ("FTHG", "FTAG", "Mål", [0.5, 1.5, 2.5]),
}
KEYS = list(STATS)
ALPHAS = [0.0, 0.005, 0.01, 0.02, 0.035, 0.05, 0.07, 0.10]
SIZES = [None, 60, 30, 15, 8, 4]      # None = Poisson
SPLIT = pd.Timestamp("2022-07-01")
BETA = 0.004                          # ligasnittets minne (ungefär en säsong)
SEASON_KEEP = 0.8                     # 20 % tillbaka mot snittet mellan säsonger
WARMUP = 60                           # matcher i ligan innan något förutsägs
DAYS_AHEAD = 8
TARGET = 100                          # experimentet utvärderas efter så många matcher
START = "2026-12-18"                  # experimentets första dag


def load(lg):
    """Alla spelade matcher i en liga, äldst först."""
    parts = []
    for f in sorted(RAW.glob(f"{lg}_*.csv")):
        d = pd.read_csv(f, encoding="utf-8-sig", encoding_errors="replace", on_bad_lines="skip")
        if "HomeTeam" not in d:
            continue
        d = d[d["HomeTeam"].notna() & d["AwayTeam"].notna()].copy()
        d["date"] = pd.to_datetime(d["Date"], dayfirst=True, errors="coerce", format="mixed")
        d["season"] = f.stem.split("_")[1]
        for h, a, _, _ in STATS.values():
            for c in (h, a):
                d[c] = pd.to_numeric(d[c], errors="coerce") if c in d else np.nan
        parts.append(d[["date", "season", "HomeTeam", "AwayTeam"] + [c for v in STATS.values() for c in v[:2]]])
    df = pd.concat(parts, ignore_index=True).dropna(subset=["date"])
    df = df.rename(columns={"HomeTeam": "home", "AwayTeam": "away"})
    return df.drop_duplicates(["date", "home", "away"]).sort_values(["date", "home"]).reset_index(drop=True)


H2H_N = 6                             # antal inbördes möten som visas i appen


def h2h(allp, home, away, n=H2H_N):
    """Senaste inbördes möten (alla ligor i datan), nyast först, vända efter den kommande matchen.
    a = det kommande hemmalagets värden, b = bortalagets, hv = 1 om hemmalaget då också spelade hemma."""
    d = allp[((allp["home"] == home) & (allp["away"] == away)) | ((allp["home"] == away) & (allp["away"] == home))]
    cv = lambda xs: [None if pd.isna(x) else int(x) for x in xs]
    out = []
    for r in d.sort_values("date", ascending=False).head(n).itertuples(index=False):
        hv = r.home == home
        own = [getattr(r, STATS[k][0 if hv else 1]) for k in KEYS]
        opp = [getattr(r, STATS[k][1 if hv else 0]) for k in KEYS]
        out.append({"d": f"{r.date:%Y-%m-%d}", "lg": r.lg, "hv": int(hv), "a": cv(own), "b": cv(opp)})
    return out


class Ratings:
    """Löpande styrkor för en liga. alpha har formen (antal statistikslag, antal varianter)."""

    def __init__(self, alpha):
        self.alpha = np.asarray(alpha, float)
        self.mu = np.zeros((2, len(KEYS)))          # ligans snitt hemma/borta
        self.n = np.zeros(len(KEYS))
        self.f, self.a = {}, {}                     # lagets egen styrka / vad laget släpper till
        self.hist = {}                              # lagets senaste egna värden (för snittet)
        self.season = None

    def _team(self, t):
        if t not in self.f:
            self.f[t] = np.ones_like(self.alpha)
            self.a[t] = np.ones_like(self.alpha)
            self.hist[t] = []
        return self.f[t], self.a[t]

    def new_season(self, s):
        if self.season is not None and s != self.season:
            for d in (self.f, self.a):
                for t in d:
                    d[t] = 1 + (d[t] - 1) * SEASON_KEEP
        self.season = s

    def predict(self, home, away):
        """Väntat antal för (hemmalaget, bortalaget), form (antal slag, antal varianter). None under uppvärmning."""
        fh, ah = self._team(home)
        fa, aa = self._team(away)
        if self.n.min() < WARMUP:
            return None
        return self.mu[0][:, None] * fh * aa, self.mu[1][:, None] * fa * ah

    def update(self, home, away, obs_h, obs_a):
        fh, ah = self._team(home)
        fa, aa = self._team(away)
        ok = ~(np.isnan(obs_h) | np.isnan(obs_a))
        if self.n.min() >= WARMUP:
            mh, ma = np.maximum(self.mu[0], 1e-6)[:, None], np.maximum(self.mu[1], 1e-6)[:, None]
            oh, oa = np.nan_to_num(obs_h)[:, None], np.nan_to_num(obs_a)[:, None]
            al = self.alpha * ok[:, None]
            nfh = fh + al * (oh / (mh * aa) - fh)
            naa = aa + al * (oh / (mh * fh) - aa)
            nfa = fa + al * (oa / (ma * ah) - fa)
            nah = ah + al * (oa / (ma * fa) - ah)
            for d, t, v in ((self.f, home, nfh), (self.a, away, naa), (self.f, away, nfa), (self.a, home, nah)):
                d[t] = np.clip(v, 0.3, 3.0)
        w = np.where(ok, np.maximum(1 / (self.n + 1), BETA), 0)
        self.mu[0] += w * (np.nan_to_num(obs_h) - self.mu[0])
        self.mu[1] += w * (np.nan_to_num(obs_a) - self.mu[1])
        self.n += ok
        self.hist[home] = (self.hist[home] + [obs_h])[-10:]
        self.hist[away] = (self.hist[away] + [obs_a])[-10:]

    def recent(self, t):
        """Lagets snitt i de senaste (högst 10) matcherna, per statistikslag."""
        h = self.hist.get(t) or []
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)      # ett slag kan sakna värden helt
            return np.nanmean(np.array(h), axis=0) if h else np.full(len(KEYS), np.nan)
        return np.nanmean(np.array(h), axis=0) if h else np.full(len(KEYS), np.nan)


def obs(row):
    return (np.array([getattr(row, STATS[k][0]) for k in KEYS], float),
            np.array([getattr(row, STATS[k][1]) for k in KEYS], float))


def walk(df, alpha):
    """Går igenom ligan match för match. Ger en rad per lag och match med prognosen FÖRE avspark."""
    R, out = Ratings(alpha), []
    for row in df.itertuples(index=False):
        R.new_season(row.season)
        p = R.predict(row.home, row.away)
        oh, oa = obs(row)
        if p is not None:
            out.append((row.date, 0, p[0], oh, R.recent(row.home), R.mu[0].copy()))
            out.append((row.date, 1, p[1], oa, R.recent(row.away), R.mu[1].copy()))
        R.update(row.home, row.away, oh, oa)
    return R, out


def pmf(lam, r, kmax):
    """Sannolikheter för 0..kmax. lam kan vara en vektor. r=None ger Poisson."""
    lam = np.atleast_1d(np.asarray(lam, float))
    p = np.empty((len(lam), kmax + 1))
    if r is None:
        p[:, 0] = np.exp(-lam)
        for k in range(kmax):
            p[:, k + 1] = p[:, k] * lam / (k + 1)
    else:
        q = lam / (r + lam)
        p[:, 0] = (r / (r + lam)) ** r
        for k in range(kmax):
            p[:, k + 1] = p[:, k] * (k + r) / (k + 1) * q
    return p


def p_over(lam, r, line):
    """Chansen att utfallet blir över linjen (t.ex. 4,5 = minst 5).
    Hel linje (t.ex. 5,0): exakt 5 ger insatsen tillbaka, så chansen räknas bland de utfall som avgör spelet."""
    k = int(math.floor(line))
    over = 1 - pmf(lam, r, k).sum(axis=1)
    if float(line) != k:
        return over
    under = pmf(lam, r, k - 1).sum(axis=1) if k >= 1 else np.zeros_like(over)
    return over / (over + under)


def loglik(lam, o, r):
    P = pmf(lam, r, int(np.nanmax(o)))
    return np.log(np.maximum(P[np.arange(len(o)), o.astype(int)], 1e-12))


def collect(alpha):
    """Alla ligor: datum, prognos, utfall, lagets 10-matcherssnitt och ligasnittet."""
    rows = []
    for lg in LEAGUES:
        rows += walk(load(lg), alpha)[1]
    date = pd.to_datetime([r[0] for r in rows])
    return date, np.array([r[2] for r in rows]), np.array([r[3] for r in rows]), \
        np.array([r[4] for r in rows]), np.array([r[5] for r in rows])


def test():
    """Trimmar alpha och spridning på tiden före SPLIT och redovisar träffbilden efter SPLIT."""
    grid = np.tile(np.array(ALPHAS), (len(KEYS), 1))
    date, lam, o, rec, mu = collect(grid)
    tune, hold = np.asarray(date < SPLIT), np.asarray(date >= SPLIT)
    params, lines_out = {}, []
    w = lines_out.append
    w("EXPERIMENT: lagets egna hörnor, kort, frisparkar, skott och mål")
    w(f"Skrivet {datetime.now():%Y-%m-%d %H:%M}. Trimmat på matcher före {SPLIT:%Y-%m-%d}, testat på matcher därefter.")
    w("Log loss: lägre är bättre. 'Snitt 10' = lagets snitt i de 10 senaste matcherna (det enkla sättet).")
    w("'Ligan' = samma chans för alla lag. Inga odds finns, så testet säger inget om modellen slår bolagen.")
    w("")
    summary = []
    for i, k in enumerate(KEYS):
        name, lines = STATS[k][2], STATS[k][3]
        good = ~np.isnan(o[:, i])
        tu = tune & good
        ll = [loglik(lam[tu, i, j], o[tu, i], None).mean() for j in range(len(ALPHAS))]
        j = int(np.argmax(ll))
        lr = [loglik(lam[tu, i, j], o[tu, i], r).mean() for r in SIZES]
        r = SIZES[int(np.argmax(lr))]
        params[k] = {"alpha": ALPHAS[j], "r": r}
        ho = hold & good & ~np.isnan(rec[:, i])
        L, O = lam[ho, i, j], o[ho, i]
        cand = {"modell": (L, r), "snitt10": (np.maximum(rec[ho, i], 0.05), None), "ligan": (mu[ho, i], r)}
        loss = {c: [] for c in cand}
        pm, ym = [], []
        for line in lines:
            y = (O > line).astype(float)
            for c, (lm, rr) in cand.items():
                p = np.clip(p_over(lm, rr, line), 1e-6, 1 - 1e-6)
                loss[c].append(-(y * np.log(p) + (1 - y) * np.log(1 - p)))
                if c == "modell":
                    pm.append(p)
                    ym.append(y)
        loss = {c: float(np.concatenate(v).mean()) for c, v in loss.items()}
        pm, ym = np.concatenate(pm), np.concatenate(ym)
        w(f"{name}: alpha {ALPHAS[j]}, spridning r {r or 'Poisson'}, {int(ho.sum())} lagmatcher i testet")
        w(f"  log loss  modell {loss['modell']:.4f}   snitt 10 {loss['snitt10']:.4f}   ligan {loss['ligan']:.4f}")
        w("  modellen sa   antal   blev")
        cal, gap = [], 0.0
        for lo in np.arange(0, 1, 0.1):
            m = (pm >= lo) & (pm < lo + 0.1)
            if m.sum() >= 300:
                a, b = float(pm[m].mean()), float(ym[m].mean())
                gap = max(gap, abs(a - b))
                cal.append([round(a, 3), round(b, 3), int(m.sum())])
                w(f"  {a:9.1%} {int(m.sum()):7d} {b:7.1%}")
        w(f"  största avvikelse {gap:.1%}")
        w("")
        summary.append({"k": k, "name": name, "n": int(ho.sum()), "model": round(loss["modell"], 4),
                        "avg10": round(loss["snitt10"], 4), "league": round(loss["ligan"], 4),
                        "gap": round(gap, 4), "cal": cal})
    PARAMS.write_text(json.dumps({"params": params, "test": summary, "split": f"{SPLIT:%Y-%m-%d}",
                                  "written": f"{datetime.now():%Y-%m-%d}"}, ensure_ascii=False, indent=1),
                      encoding="utf-8")
    REPORTS.mkdir(exist_ok=True)
    (REPORTS / "props_test.txt").write_text("\n".join(lines_out) + "\n", encoding="utf-8")
    print("\n".join(lines_out))


def upcoming(lg, today):
    """Kommande matcher (inom DAYS_AHEAD dagar) ur matchlistorna som odds_api.py och step5 använder."""
    parts = []
    for name in (f"{lg}_manual_fixtures.csv", f"{lg}_api_fixtures.csv"):
        f = HERE / "data" / name
        if f.exists():
            parts.append(pd.read_csv(f, usecols=["date", "time", "home", "away"], dtype={"time": str}))
    if not parts:
        return pd.DataFrame(columns=["match_id", "date", "time", "home", "away"])
    m = pd.concat(parts, ignore_index=True)
    m["date"] = pd.to_datetime(m["date"], errors="coerce")
    m = m.dropna(subset=["date", "home", "away"]).drop_duplicates(["date", "home", "away"], keep="last")
    m = m[(m["date"] >= today) & (m["date"] <= today + timedelta(days=DAYS_AHEAD))].copy()
    m["match_id"] = lg + "_" + m["date"].dt.strftime("%Y%m%d") + "_" + m["home"] + "_" + m["away"]
    return m[["match_id", "date", "time", "home", "away"]]


def forecast(lg, today, params):
    """Prognos per lag för kommande matcher. Bara matcher före i dag används (grundregel 1 och 3)."""
    df = load(lg)
    df = df[df["date"] < today]
    alpha = np.array([[params[k]["alpha"]] for k in KEYS])
    R, _ = walk(df, alpha)
    out = []
    for m in upcoming(lg, today).itertuples(index=False):
        if m.home not in R.f or m.away not in R.f:
            continue                                  # okänt lag (nykomling utan matcher): hoppas över
        p = R.predict(m.home, m.away)
        if p is None:
            continue
        for side, team, opp in ((0, m.home, m.away), (1, m.away, m.home)):
            rec = R.recent(team)
            out.append({"league": lg, "match_id": m.match_id, "date": f"{m.date:%Y-%m-%d}",
                        "time": m.time if isinstance(m.time, str) else "", "home": m.home, "away": m.away,
                        "side": "H" if side == 0 else "A", "team": team, "n": len(R.hist[team]),
                        **{f"lam_{k}": round(float(p[side][i, 0]), 3) for i, k in enumerate(KEYS)},
                        **{f"avg_{k}": round(float(rec[i]), 2) if not np.isnan(rec[i]) else None
                           for i, k in enumerate(KEYS)},
                        "last": [[None if np.isnan(v[i]) else int(v[i]) for v in R.hist[team]]
                                 for i in range(len(KEYS))]})
    return out, df


def market():
    """Pinnacles hörnodds: {(match_id, sida): [[linje, över, under, rättvis chans över], ...]} och hämttid."""
    if not ODDS.exists():
        return {}, {}
    o = pd.read_csv(ODDS)
    out, at = {}, {}
    for r in o.itertuples(index=False):
        if r.over > 1 and r.under > 1:
            fair = (1 / r.over) / (1 / r.over + 1 / r.under)       # marginalen delas lika
            out.setdefault((r.match_id, r.side), []).append([float(r.line), float(r.over), float(r.under), round(fair, 4)])
            at[r.match_id] = r.fetched
    return out, at


def main_line(lines):
    """Linjen där över och under är mest jämna."""
    return min(lines, key=lambda x: abs(x[3] - 0.5)) if lines else None


def update_log(rows, played, today):
    """Facit. Prognosen får ändras fram till matchdagen och låses sedan. Utfallet fylls i efteråt."""
    cols = ["league", "match_id", "date", "time", "home", "away", "side", "team", "n"] + \
           [f"lam_{k}" for k in KEYS] + [f"avg_{k}" for k in KEYS] + ["mk_line", "mk_p"] + [f"act_{k}" for k in KEYS]
    log = pd.read_csv(LOG, dtype={"time": str}) if LOG.exists() else pd.DataFrame(columns=cols)
    new = pd.DataFrame(rows, columns=[c for c in cols if not c.startswith("act_")])
    if len(new):
        keep = log[~(log["match_id"].isin(new["match_id"]) & (log["date"] >= f"{today:%Y-%m-%d}"))]
        new = new[~new["match_id"].isin(keep["match_id"])]
        log = pd.concat([keep, new], ignore_index=True) if len(keep) else new.reindex(columns=cols)
    if len(log):
        res = {}
        for lg, df in played.items():
            for r in df.itertuples(index=False):
                oh, oa = obs(r)
                res[(lg, f"{r.date:%Y-%m-%d}", r.home, r.away)] = (oh, oa)
        for idx, r in log[log[f"act_{KEYS[0]}"].isna()].iterrows():
            hit = res.get((r["league"], r["date"], r["home"], r["away"]))
            if hit is not None and not np.isnan(hit[0][0]):
                v = hit[0] if r["side"] == "H" else hit[1]
                for i, k in enumerate(KEYS):
                    log.at[idx, f"act_{k}"] = v[i]
    log = log.reindex(columns=cols).sort_values(["date", "league", "match_id", "side"]).reset_index(drop=True)
    log.to_csv(LOG, index=False)
    return log


def live(log, params):
    """Träffbild i skarpt läge: huvudlinjen (närmast det väntade antalet) per lag och statistikslag."""
    done = log[log[f"act_{KEYS[0]}"].notna()]
    out = {"matches": int(done["match_id"].nunique()), "target": TARGET, "start": START, "stats": []}
    for k in KEYS:
        d = done[done[f"act_{k}"].notna() & done[f"lam_{k}"].notna()]
        if not len(d):
            out["stats"].append({"k": k, "n": 0})
            continue
        lam, act = d[f"lam_{k}"].to_numpy(float), d[f"act_{k}"].to_numpy(float)
        line = np.floor(lam) + 0.5
        p = np.array([p_over([l], params[k]["r"], ln)[0] for l, ln in zip(lam, line)])
        y = (act > line).astype(float)
        avg = d[f"avg_{k}"].to_numpy(float)
        ok = ~np.isnan(avg)
        if k == "c" and "mk_p" in d and d["mk_p"].notna().any():
            # Hörnor där Pinnacle fanns: vem låg närmast, modellen eller marknaden? (Brier, lägre är bättre)
            m = d[d["mk_p"].notna() & (d["act_c"] != d["mk_line"])]      # exakt på hel linje = insatsen tillbaka, räknas inte
            ym = (m["act_c"].to_numpy(float) > m["mk_line"].to_numpy(float)).astype(float)
            pm = np.array([p_over([l], params[k]["r"], ln)[0] for l, ln in zip(m["lam_c"], m["mk_line"])])
            out["market"] = {"n": int(len(m)), "model": round(float(((pm - ym) ** 2).mean()), 4),
                             "pinnacle": round(float(((m["mk_p"].to_numpy(float) - ym) ** 2).mean()), 4),
                             "coin": 0.25}
        out["stats"].append({"k": k, "n": int(len(d)), "said": round(float(p.mean()), 4),
                             "was": round(float(y.mean()), 4),
                             "exp": round(float(lam.mean()), 2), "act": round(float(act.mean()), 2),
                             "mae": round(float(np.abs(lam - act).mean()), 3),
                             "mae_avg": round(float(np.abs(avg[ok] - act[ok]).mean()), 3) if ok.any() else None})
    return out


def run(today=None):
    today = pd.Timestamp(today or datetime.now().date())
    saved = json.loads(PARAMS.read_text(encoding="utf-8"))
    params = saved["params"]
    rows, played, failed = [], {}, []
    for lg in LEAGUES:
        try:
            r, df = forecast(lg, today, params)
            rows += r
            played[lg] = df
        except Exception as e:                        # en trasig liga ska inte stoppa de andra
            failed.append(f"{lg}: {e}")
    mk, mk_at = market()
    for r in rows:                                    # marknadens huvudlinje sparas i facit (bara hörnor)
        ml = main_line(mk.get((r["match_id"], r["side"])))
        r["mk_line"], r["mk_p"] = (ml[0], ml[3]) if ml else (None, None)
    log = update_log(rows, played, today)
    lv = niva.level()
    matches = {}
    for r in rows:
        m = matches.setdefault(r["match_id"], {"id": r["match_id"], "league": r["league"],
                                               "leagueName": LEAGUES[r["league"]], "date": r["date"],
                                               "time": r["time"], "home": r["home"], "away": r["away"]})
        m["h" if r["side"] == "H" else "a"] = {"n": r["n"], "lam": [r[f"lam_{k}"] for k in KEYS],
                                              "avg": [r[f"avg_{k}"] for k in KEYS],
                                              "last": r["last"],
                                              **({"mk": mk[(r["match_id"], r["side"])]} if (r["match_id"], r["side"]) in mk else {})}
        if r["match_id"] in mk_at:
            m["mkAt"] = mk_at[r["match_id"]]
    if played:                                        # inbördes möten, bara redan spelade matcher
        allp = pd.concat([d.assign(lg=k) for k, d in played.items()], ignore_index=True)
        allp = allp[allp["date"] < today].drop_duplicates(["date", "home", "away"])
        for m in matches.values():
            m["h2h"] = h2h(allp, m["home"], m["away"])
    done = log[log[f"act_{KEYS[0]}"].notna()]
    cut = f"{today - timedelta(days=75):%Y-%m-%d}"
    results = {}
    for r in done[done["date"] >= cut].itertuples(index=False):
        results.setdefault(r.match_id, {})[r.side] = [None if pd.isna(getattr(r, f"act_{k}")) else int(getattr(r, f"act_{k}")) for k in KEYS]
    data = {"updated": f"{datetime.now():%Y-%m-%d %H:%M}", "experiment": True, "target": TARGET, "start": START,
            "stats": [{"k": k, "name": STATS[k][2], "r": params[k]["r"], "lines": STATS[k][3]} for k in KEYS],
            "matches": sorted(matches.values(), key=lambda m: (m["date"], m["time"], m["league"], m["home"])),
            "live": live(log, params), "test": saved.get("test", []), "split": saved.get("split"),
            "results": results, "problems": failed,
            "level": {"code": lv["code"], "leagues": [LEAGUES[c] for c in lv["corner_leagues"]],
                      "all": [{"code": c, "name": v["name"], "price": v["price"]} for c, v in niva.LEVELS.items()]}}
    txt = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    (WEB / "props.json").write_text(txt, encoding="utf-8")
    (WEB / "props.js").write_text("window.PROPS = " + txt + ";\n", encoding="utf-8")
    print(f"props: {len(matches)} kommande matcher, {data['live']['matches']} av {TARGET} matcher i facit"
          + (f", fel: {failed}" if failed else ""))
    return data


if __name__ == "__main__":
    test() if len(sys.argv) > 1 and sys.argv[1] == "test" else run()
