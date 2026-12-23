"""Steg 5 – drift: prognos och värdesignaler för kommande omgång.

Kör:  python step5_drift.py E0,E1,SP1        (hämtar ny data först)
      python step5_drift.py ALLA             (alla tio ligor)
      python step5_drift.py E0 --offline     (använder sparad data)

Per liga och vecka:
1. Hämtar resultat + kommande matcher från football-data.co.uk (steg 1).
2. Marknadens rättvisa sannolikhet = marknadssnittets odds (Avg) med marginalen
   borttagen med power-metoden. Det är huvudprognosen.
3. Värde = bästa odds bland bolagen × rättvis P − 1. Signal om värdet ≥ 1 % (stark ≥ 2 %).
   Testat 2025/26–2026/27, alla tio ligor: 1 % → CLV +4,5 % (227 spel), 2 % → +7,9 % (LOGG.md).
4. Elo→LR (tränad på alla spelade matcher före i dag) visas som jämförelse. Den
   har inte slagit marknaden och ger aldrig signal.
5. Loggar allt i data/drift_log.csv. En match loggas första gången den syns. Blir den
   en signal i en senare körning (före avspark) låses signalen då, med de oddsen.
   Senare körningar fyller i stängningsodds, resultat, CLV och vinst för spelade matcher.
   CLV räknas för ALLA matcher (utfallet med störst värde), så att sambandet värde → CLV
   kan följas långt innan 300 signaler finns (kalibrering).
5b. Oddskontroll per match: marginal i snittet, arbitrage (summan av 1/bästa odds < 100 %)
   och varning när värdet är orimligt stort (≥ 10 %, troligen felodds eller fel lag).
6. Skriver ../reports/<LIGA>_prognos.txt och ../web/data.json (till gränssnittet).

Saknas kommande matcher i fixtures-filen kan de läggas i data/<LIGA>_manual_fixtures.csv
(date,home,away,odds_h,odds_d,odds_a,best_h,best_d,best_a). Lagnamn som i football-data.
"""
import json
import sys
from datetime import date, datetime
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from odds import power_fair
from step2_features import build_features
from step3_model import LABELS, outcome

HERE = Path(__file__).parent
REPORTS = HERE.parent / "reports"
WEB = HERE.parent / "web"
LOG = HERE / "data" / "drift_log.csv"
DAYS_AHEAD = 8
VALUE = 0.01
STRONG = 0.02
CHECK = 0.10                 # värde över detta: kontrollera, troligen felodds/fel matchning
KELLY_FRACTION = 0.25        # kvarts-Kelly
KELLY_CAP = 0.02             # aldrig mer än 2 % av kassan på ett spel
BUCKETS = [(-1.0, 0.0, "under 0 %"), (0.0, VALUE, "0–1 %"), (VALUE, STRONG, "1–2 %"), (STRONG, 9.0, "minst 2 %")]
LEAGUES = {"E0": "Premier League", "E1": "Championship", "SP1": "La Liga", "I1": "Serie A",
           "D1": "Bundesliga", "F1": "Ligue 1", "P1": "Primeira Liga", "N1": "Eredivisie",
           "B1": "Pro League", "T1": "Süper Lig"}
LOG_COLS = ["logged", "league", "match_id", "date", "time", "home", "away",
            "elo_H", "elo_D", "elo_A", "fair_H", "fair_D", "fair_A",
            "avg_h", "avg_d", "avg_a", "best_h", "best_d", "best_a", "pick", "value",
            "close_h", "close_d", "close_a", "hg", "ag", "clv", "profit", "manual_note",
            "signal_at", "margin", "pin_h", "pin_d", "pin_a", "mclv"]


def add_manual(df, lg):
    """Lägger till matcher från manuell fil om de inte redan finns."""
    for name in (f"{lg}_manual_fixtures.csv", f"{lg}_api_fixtures.csv"):   # manuell fil går först
        df = add_file(df, lg, HERE / "data" / name, override=name.endswith("api_fixtures.csv"))
    return df


def add_file(df, lg, f, override=False):
    """override: API-raden (svenska bolags bästa odds) ersätter football-datas framtida rad för samma match."""
    if not f.exists():
        return df
    man = pd.read_csv(f, parse_dates=["date"])
    if man.empty:
        return df
    known = set(df["home"]) | set(df["away"])
    bad = sorted((set(man["home"]) | set(man["away"])) - known)
    if bad:
        raise ValueError(f"Okända lagnamn i {f.name}: {bad}. Använd namnen i {lg}_matches.csv.")
    new = pd.DataFrame({
        "match_id": lg + "_" + man["date"].dt.strftime("%Y%m%d") + "_" + man["home"] + "_" + man["away"],
        "season": df["season"].max(), "date": man["date"], "home": man["home"], "away": man["away"],
        "odds_src": "manual"})
    for k in "hda":
        new[f"open_{k}"] = man.get(f"odds_{k}")
        new[f"max_{k}"] = man.get(f"best_{k}", man.get(f"odds_{k}"))
        new[f"book_{k}"] = man.get(f"book_{k}")
        new[f"pin_{k}"] = man.get(f"pin_{k}")
    new["time"] = man.get("time")
    if override:
        df = df[~(df["match_id"].isin(new["match_id"]) & df["hg"].isna())]
    new = new[~new["match_id"].isin(df["match_id"])]
    return pd.concat([df, new], ignore_index=True)


def value_signals(fair, best):
    """Utfallet med störst värde (bästa odds × rättvis P − 1) per match."""
    v = fair * best - 1
    ok = ~np.isnan(v).all(axis=1)
    pick = np.where(ok, np.argmax(np.where(np.isnan(v), -9, v), axis=1), 0)
    val = np.where(ok, v[np.arange(len(v)), pick], np.nan)
    return pick, val


def forecast(df, today, days_ahead=DAYS_AHEAD):
    """Prognos för matcher från och med i dag. Bara matcher före i dag används (grundregel 1 och 3)."""
    df = df.sort_values(["date", "home"]).reset_index(drop=True).copy()
    future = df["date"] >= today
    df.loc[future, ["hg", "ag", "hst", "ast", "close_h", "close_d", "close_a"]] = np.nan
    feats = build_features(df)
    d = df.merge(feats[["elo_d"]], left_on="match_id", right_index=True)
    train = d[d["hg"].notna() & d["ag"].notna() & (d["date"] < today)]
    model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
    model.fit(train[["elo_d"]], outcome(train["hg"], train["ag"]))
    up = d[future & (d["date"] < today + pd.Timedelta(days=days_ahead))].copy()
    if not len(up):
        return up
    up[[f"elo_{l}" for l in LABELS]] = model.predict_proba(up[["elo_d"]])[:, np.argsort(model.classes_)]
    up[[f"fair_{l}" for l in LABELS]] = power_fair(up[["open_h", "open_d", "open_a"]])
    if "max_h" not in up:
        up[["max_h", "max_d", "max_a"]] = np.nan
    best = up[["max_h", "max_d", "max_a"]].to_numpy(float)
    best = np.where(np.isnan(best), up[["open_h", "open_d", "open_a"]].to_numpy(float), best)
    up[["best_h", "best_d", "best_a"]] = best
    pick, val = value_signals(up[[f"fair_{l}" for l in LABELS]].to_numpy(float), best)
    up["pick"], up["value"] = np.array(LABELS)[pick], val
    avg = up[["open_h", "open_d", "open_a"]].to_numpy(float)
    up["margin"] = (1 / avg).sum(axis=1) - 1                 # bolagens marginal i snittet
    up["book_sum"] = (1 / best).sum(axis=1)                  # < 1 = arbitrage mellan svenska bolag
    up["arb"] = up["book_sum"] < 1
    up["check"] = up["value"] >= CHECK
    odds = best[np.arange(len(up)), pick]
    up["stake"] = kelly(val, odds)
    for k in "hda":
        if f"pin_{k}" not in up:
            up[f"pin_{k}"] = np.nan
    return up


def only_playable(up):
    """Signal bara på odds från svenska bolag (oddstjänsten) eller manuell fil.
    Saknas matchen där kommer raden från football-data, med Pinnacle som rättvist pris och Max bland alla
    bolag som bästa odds. Det oddset går inte säkert att spela i Sverige, så bästa odds, värde och insats töms."""
    if not len(up) or "odds_src" not in up:
        return up
    up = up.copy()
    res = (up["odds_src"] != "manual").to_numpy()
    up.loc[res, ["best_h", "best_d", "best_a", "value", "book_sum"]] = np.nan
    up.loc[res, ["arb", "check"]] = False
    up.loc[res, "stake"] = 0.0
    return up


def kelly(value, odds):
    """Insats som andel av kassan: kvarts-Kelly, tak KELLY_CAP. Kelly = värde / (odds − 1)."""
    value, odds = np.asarray(value, float), np.asarray(odds, float)
    with np.errstate(invalid="ignore", divide="ignore"):
        f = KELLY_FRACTION * value / (odds - 1)
    return np.where(np.isfinite(f) & (value >= VALUE), np.clip(f, 0, KELLY_CAP), 0.0)


def report(lg, up, today):
    lines = [f"{lg} {LEAGUES.get(lg, '')} – prognos {today.date()}",
             f"Rättvis P = marknadssnittet utan marginal (power). Signal = bästa odds ger ≥{VALUE:.0%} värde.", ""]
    if not len(up):
        lines.append(f"Inga matcher de närmaste {DAYS_AHEAD} dagarna i fixtures-filen.")
        return "\n".join(lines)
    lines.append(f"{'Datum':<11}{'Match':<32}{'Rättvis 1/X/2':<20}{'Bästa odds':<19}{'Elo 1/X/2':<17}Signal")
    for r in up.itertuples():
        fair = "/".join(f"{getattr(r, f'fair_{l}'):.0%}" for l in LABELS) if not np.isnan(r.fair_H) else "–"
        best = "/".join(f"{x:.2f}" for x in (r.best_h, r.best_d, r.best_a)) if not np.isnan(r.best_h) else "–"
        elo = "/".join(f"{getattr(r, f'elo_{l}'):.0%}" for l in LABELS)
        sig = f"{'1X2'[LABELS.index(r.pick)]} @ {getattr(r, 'best_' + r.pick.lower()):.2f} ({r.value:+.1%})" \
            if r.value >= VALUE else ""
        lines.append(f"{r.date.date()!s:<11}{(r.home + ' – ' + r.away)[:31]:<32}{fair:<20}{best:<19}{elo:<17}{sig}")
    return "\n".join(lines)


SNAP = ["elo_H", "elo_D", "elo_A", "fair_H", "fair_D", "fair_A", "avg_h", "avg_d", "avg_a",
        "best_h", "best_d", "best_a", "pick", "value", "margin", "pin_h", "pin_d", "pin_a"]


TEXT_COLS = ["logged", "league", "match_id", "time", "home", "away", "pick", "manual_note", "signal_at"]


def is_signal(v):
    return pd.notna(v) and float(v) >= VALUE


def update_log(lg, up, df, now, log=None):
    """Loggen är facit. Regler (allt före avspark, inget i efterhand):
    - En match loggas första gången den syns. Saknade den då svenska odds (inget värde) skrivs
      den första prognosen med värde in senare.
    - Blir den en signal senare (före avspark) skrivs den körningens prognos in och signalen låses.
    - En låst signal ändras aldrig, även om värdet försvinner.
    - Spelade matcher fylls i med stängning och resultat. CLV för utfallet med störst värde
      räknas för alla matcher (mclv); CLV och vinst för signaler (clv, profit)."""
    if log is None:
        log = pd.read_csv(LOG, parse_dates=["date"]) if LOG.exists() else pd.DataFrame(columns=LOG_COLS)
    log = log.reindex(columns=LOG_COLS).astype({c: object for c in TEXT_COLS})
    if len(up):
        snap = up.rename(columns={"open_h": "avg_h", "open_d": "avg_d", "open_a": "avg_a"}).assign(
            logged=now, league=lg, manual_note="")
        snap["signal_at"] = np.where(snap["value"] >= VALUE, now, None)
        snap = snap.reindex(columns=LOG_COLS)
        pos = {mid: i for i, mid in log["match_id"].items()}
        for r in snap.itertuples(index=False):
            i = pos.get(r.match_id)
            if i is None or not pd.isna(log.at[i, "hg"]):
                continue
            first_real = pd.isna(log.at[i, "value"]) and pd.notna(r.value)   # först utan svenska odds
            if first_real or (not is_signal(log.at[i, "value"]) and is_signal(r.value)):
                for c in SNAP + ["signal_at"]:
                    log.at[i, c] = getattr(r, c)
        new = snap[~snap["match_id"].isin(log["match_id"])]
        log = new if not len(log) else pd.concat([log, new], ignore_index=True)
    res = df.set_index("match_id")
    for i, r in log[log["league"] == lg].iterrows():
        if r["match_id"] not in res.index or pd.isna(res.at[r["match_id"], "hg"]):
            continue
        m = res.loc[r["match_id"]]
        for c in ("close_h", "close_d", "close_a", "hg", "ag"):
            log.at[i, c] = m[c]
        if not isinstance(r["pick"], str) or pd.isna(r["value"]):
            continue
        k = LABELS.index(r["pick"])
        odds = float(r[f"best_{'hda'[k]}"])
        close = [m["close_h"], m["close_d"], m["close_a"]]
        clv = np.nan if any(pd.isna(x) for x in close) else odds * power_fair([close])[0, k] - 1
        log.at[i, "mclv"] = clv
        if r["value"] < VALUE:
            continue
        log.at[i, "clv"] = clv
        log.at[i, "profit"] = odds - 1 if outcome(m["hg"], m["ag"]) == k else -1.0
    log = log.reindex(columns=LOG_COLS)
    LOG.parent.mkdir(exist_ok=True)
    log.to_csv(LOG, index=False)
    return log


def track_record(log, lg=None):
    """Avgjorda signaler: antal, snitt-CLV, ROI."""
    b = log[log["profit"].notna()] if lg is None else log[(log["league"] == lg) & log["profit"].notna()]
    clv = b["clv"].dropna()
    return {"n": int(len(b)), "clv": float(clv.mean()) if len(clv) else None,
            "roi": float(b["profit"].mean()) if len(b) else None}


def calibration(log):
    """Alla avgjorda matcher grupperade efter värdet vid prognosen: snitt-CLV per grupp.
    Fungerar värdemåttet ska CLV stiga med värdet. Ger svar långt före 300 signaler."""
    b = log[log["mclv"].notna()]
    out = []
    for lo, hi, name in BUCKETS:
        g = b[(b["value"] >= lo) & (b["value"] < hi)]["mclv"]
        out.append({"bucket": name, "n": int(len(g)), "clv": float(g.mean()) if len(g) else None,
                    "se": float(g.std(ddof=1) / np.sqrt(len(g))) if len(g) > 1 else None})
    return out


def accuracy(log):
    """Log loss på avgjorda matcher: marknadens rättvisa chans mot Elo (lägre är bättre)."""
    b = log[log["hg"].notna() & log["fair_H"].notna()]
    if not len(b):
        return {"n": 0, "market": None, "elo": None}
    y = np.asarray(outcome(b["hg"].to_numpy(float), b["ag"].to_numpy(float)))
    r = np.arange(len(b))
    ll = lambda P: float(-np.log(np.clip(P[r, y], 1e-9, 1)).mean())
    return {"n": int(len(b)), "market": ll(b[["fair_H", "fair_D", "fair_A"]].to_numpy(float)),
            "elo": ll(b[["elo_H", "elo_D", "elo_A"]].to_numpy(float))}


def num(x, d=4):
    return None if x is None or pd.isna(x) else round(float(x), d)


def backtest_summary(name="signaltest.json"):
    """Ett historiskt signaltest (signal_test.py eller signal_long_test.py), för Facit."""
    f = REPORTS / name
    try:
        return json.loads(f.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def export_json(results, log, now, ou=None, ou_log=None, failed=()):
    """Allt gränssnittet behöver, i en fil."""
    out = {"updated": now, "value_threshold": VALUE, "strong_threshold": STRONG, "check_threshold": CHECK,
           "kelly_fraction": KELLY_FRACTION, "kelly_cap": KELLY_CAP,
           "track": track_record(log), "calibration": calibration(log), "accuracy": accuracy(log),
           "pending": int(log["value"].ge(VALUE).sum() - log["profit"].notna().sum()),
           "backtest": backtest_summary(),
           "long_backtest": backtest_summary("signaltest_lang.json"), "leagues": []}
    f = HERE / "data" / "api_state.json"          # skrivs av odds_api.py: när ligans odds hämtades
    odds_at = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    f = HERE / "data" / "api_status.json"         # hinder vid senaste oddshämtningen, i klartext
    out["problems"] = list(json.loads(f.read_text(encoding="utf-8")).get("problems", [])) if f.exists() else []
    if failed:
        out["problems"].append(f"Beräkningen misslyckades för: {', '.join(LEAGUES.get(x, x) for x in failed)}. "
                               "De ligorna visas inte eller visar äldre data.")
    for lg, up in results.items():
        matches = []
        for r in (up.itertuples() if len(up) else []):
            matches.append({
                "id": r.match_id, "date": str(r.date.date()), "time": None if pd.isna(r.time) else str(r.time),
                "home": r.home, "away": r.away,
                "fair": [num(getattr(r, f"fair_{l}")) for l in LABELS],
                "elo": [num(getattr(r, f"elo_{l}")) for l in LABELS],
                "avg": [num(x, 2) for x in (r.open_h, r.open_d, r.open_a)],
                "best": [num(x, 2) for x in (r.best_h, r.best_d, r.best_a)],
                "books": [None if pd.isna(b) else str(b) for b in (getattr(r, f"book_{k}", None) for k in "hda")],
                "pick": r.pick if num(r.value) is not None and r.value >= VALUE else None,
                "value": num(r.value), "margin": num(r.margin), "book_sum": num(r.book_sum),
                "arb": bool(r.arb), "check": bool(r.check), "stake": num(r.stake),
                "ou": (ou or {}).get(r.match_id)})
        out["leagues"].append({"code": lg, "name": LEAGUES.get(lg, lg), "matches": matches,
                               "odds_at": odds_at.get(lg),
                               "track": track_record(log, lg)})
    settled = log[log["profit"].notna()].sort_values("date", ascending=False).head(60)
    out["history"] = [{"date": str(pd.Timestamp(r.date).date()), "league": r.league, "home": r.home,
                       "away": r.away, "pick": r.pick, "odds": num(getattr(r, f"best_{r.pick.lower()}"), 2),
                       "result": f"{int(r.hg)}–{int(r.ag)}", "clv": num(r.clv), "profit": num(r.profit, 2)}
                      for r in settled.itertuples()]
    if ou_log is not None:
        from totals import summary
        out["totals"] = summary(ou_log)
    WEB.mkdir(exist_ok=True)
    txt = json.dumps(out, ensure_ascii=False, indent=1)
    (WEB / "data.json").write_text(txt, encoding="utf-8")
    (WEB / "data.js").write_text("window.ODDS = " + txt + ";\n", encoding="utf-8")   # fungerar även lokalt (file://)


def run(lg, today, online=True):
    if online:
        from step1_data import build
        build(lg).to_csv(HERE / "data" / f"{lg}_matches.csv", index=False)
    df = pd.read_csv(HERE / "data" / f"{lg}_matches.csv", parse_dates=["date"])
    df = add_manual(df, lg)
    up = only_playable(forecast(df, today))
    REPORTS.mkdir(exist_ok=True)
    (REPORTS / f"{lg}_prognos.txt").write_text(report(lg, up, today), encoding="utf-8")
    return df, up


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    arg = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("-") else "E0"
    leagues = list(LEAGUES) if arg.upper() == "ALLA" else arg.split(",")
    today, now = pd.Timestamp(date.today()), datetime.now().strftime("%Y-%m-%d %H:%M")
    import totals
    status, results, log = [], {}, None
    ou, ou_log = {}, None
    for lg in leagues:
        try:
            df, up = run(lg, today, online="--offline" not in sys.argv)
            log = update_log(lg, up, df, now)
            results[lg] = up
            odds = totals.load_odds(lg)
            if odds is not None:
                over = totals.forecast(odds, lg, today)
                ou_log = totals.update_log(over, df)
                ou.update({r.match_id: totals.match_json(r) for r in over.itertuples()})
            print(report(lg, up, today), "\n")
            status.append(f"{lg}: {len(up)} matcher, {int((up['value'] >= VALUE).sum()) if len(up) else 0} signaler")
        except Exception as e:          # noqa: BLE001 – loggas och nästa liga körs
            status.append(f"{lg}: FEL {type(e).__name__}: {e}")
    if log is not None:
        export_json(results, log, now, ou, ou_log, failed=[x for x in leagues if x not in results])
        t = track_record(log)
        status.append(f"Facit: {t['n']} avgjorda signaler"
                      + (f", CLV {t['clv']:+.1%}, ROI {t['roi']:+.1%}" if t["n"] and t["clv"] is not None else ""))
    line = f"{now}  " + " | ".join(status)
    with open(REPORTS / "korlogg.txt", "a", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)
    sys.exit(1 if any("FEL" in s for s in status) else 0)
