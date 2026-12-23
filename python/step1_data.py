"""Steg 1 – data från football-data.co.uk.

Kör:  python step1_data.py E0
Skapar data/<LIGA>_matches.csv och ../reports/<LIGA>_steg1.txt

Odds: Pinnacle (PSH/PSCH) i första hand. Saknas de används marknadssnittet
(AvgH/AvgCH). Kolumnen odds_src säger vilken källa raden har.
"""
import sys
import time
from datetime import date
from io import StringIO
from pathlib import Path

import pandas as pd
import requests
from zoneinfo import ZoneInfo

HERE = Path(__file__).parent
RAW = HERE / "data" / "raw"
OUT = HERE / "data"
REPORTS = HERE.parent / "reports"
URL = "https://www.football-data.co.uk/mmz4281/{s}/{lg}.csv"
FIRST_SEASON = 2015          # 2015/16
TODAY = pd.Timestamp(date.today())

# Lagnamn som skiljer sig mellan säsonger -> ett namn
NAME_FIX = {}


def seasons():
    last = TODAY.year if TODAY.month >= 7 else TODAY.year - 1
    return [f"{y % 100:02d}{(y + 1) % 100:02d}" for y in range(FIRST_SEASON, last + 1)]


def fetch(lg, s):
    """Hämta en säsong. Gamla säsonger cachas, innevarande hämtas alltid om."""
    RAW.mkdir(parents=True, exist_ok=True)
    f = RAW / f"{lg}_{s}.csv"
    current = s == seasons()[-1]
    if not f.exists() or current:
        for attempt in range(4):
            try:
                time.sleep(2 + 5 * attempt)   # snäll mot servern
                r = requests.get(URL.format(s=s, lg=lg), headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
                r.raise_for_status()
                break
            except requests.RequestException:
                if attempt == 3:
                    raise
        f.write_bytes(r.content)
    text = f.read_bytes().decode("utf-8-sig", errors="replace")
    return pd.read_csv(StringIO(text), on_bad_lines="skip")


def pick(df, cols):
    """Första kolumnen i listan som finns, annars tom."""
    for c in cols:
        if c in df.columns:
            return pd.to_numeric(df[c], errors="coerce")
    return pd.Series(float("nan"), index=df.index)


def swedish_time(dates, times):
    """football-data anger avspark i brittisk tid. Appen och oddstjänsten använder svensk tid
    (en timme senare, även under sommartid). Datumet behålls, så att match_id inte ändras."""
    t = pd.to_datetime(dates.dt.strftime("%Y-%m-%d") + " " + times.astype(str).str.strip(),
                       format="%Y-%m-%d %H:%M", errors="coerce")
    ok = t.notna()
    out = pd.Series(None, index=times.index, dtype=object)
    loc = (t[ok].dt.tz_localize(ZoneInfo("Europe/London"), ambiguous="NaT", nonexistent="NaT")
           .dt.tz_convert(ZoneInfo("Europe/Stockholm")))
    out[ok] = loc.dt.strftime("%H:%M").where(loc.notna(), None)
    return out


def tidy(df, s):
    df = df.dropna(subset=["HomeTeam", "AwayTeam"]).copy()
    out = pd.DataFrame({
        "season": s,
        "date": pd.to_datetime(df["Date"], format="mixed", dayfirst=True, errors="coerce"),
        "time": None,
        "home": df["HomeTeam"].str.strip().replace(NAME_FIX),
        "away": df["AwayTeam"].str.strip().replace(NAME_FIX),
        "hg": pick(df, ["FTHG"]), "ag": pick(df, ["FTAG"]),
        "hst": pick(df, ["HST"]), "ast": pick(df, ["AST"]),
    })
    if "Time" in df.columns:
        out["time"] = swedish_time(out["date"], df["Time"])
    ps_open = [pick(df, [c]) for c in ("PSH", "PSD", "PSA")]
    ps_close = [pick(df, [c]) for c in ("PSCH", "PSCD", "PSCA")]
    av_open = [pick(df, [c]) for c in ("AvgH", "AvgD", "AvgA")]
    av_close = [pick(df, [c]) for c in ("AvgCH", "AvgCD", "AvgCA")]
    has_ps = ps_open[0].notna() & ps_close[0].notna()
    for i, k in enumerate("hda"):
        out[f"open_{k}"] = ps_open[i].where(has_ps, av_open[i])
        out[f"close_{k}"] = ps_close[i].where(has_ps, av_close[i])
    for k, c in zip("hda", "HDA"):      # bästa odds bland bolagen vid öppning (för oddsjämförelse)
        out[f"max_{k}"] = pick(df, [f"Max{c}", f"BbMx{c}"])
        out[f"b365_{k}"] = pick(df, [f"B365{c}"])
        named = pd.concat([pick(df, [f"{b}{c}"]) for b in ("B365", "BW", "WH", "VC")], axis=1)
        out[f"bk_{k}"] = named.max(axis=1)     # bästa av fyra namngivna bolag
    for side, sign in (("over", ">"), ("under", "<")):     # över/under 2,5 mål, snitt och bästa
        out[f"open_{side}"] = pick(df, [f"Avg{sign}2.5", f"BbAv{sign}2.5"])
        out[f"close_{side}"] = pick(df, [f"AvgC{sign}2.5"])
        out[f"max_{side}"] = pick(df, [f"Max{sign}2.5", f"BbMx{sign}2.5"])
    out["odds_src"] = "pinnacle"
    out.loc[~has_ps, "odds_src"] = "avg"
    out.loc[out["open_h"].isna() & out["close_h"].isna(), "odds_src"] = "none"
    return out


def fixtures(lg):
    """Kommande matcher från fixtures.csv (hämtas alltid om)."""
    r = requests.get("https://www.football-data.co.uk/fixtures.csv",
                     headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
    r.raise_for_status()
    fx = pd.read_csv(StringIO(r.content.decode("utf-8-sig", errors="replace")), on_bad_lines="skip")
    fx = fx[fx["Div"] == lg]
    return tidy(fx, seasons()[-1]) if len(fx) else None


def build(lg):
    parts = [tidy(fetch(lg, s), s) for s in seasons()]
    fx = fixtures(lg)
    if fx is not None:
        parts.append(fx)
    df = pd.concat(parts, ignore_index=True)
    df = df.drop_duplicates(["date", "home", "away"], keep="first")
    # Grundregel 3: resultat från i dag eller senare används inte
    future = df["date"] >= TODAY
    df.loc[future, ["hg", "ag", "hst", "ast"]] = float("nan")
    df = df.sort_values(["date", "home"]).reset_index(drop=True)
    df.insert(0, "match_id", lg + "_" + df["date"].dt.strftime("%Y%m%d") + "_" + df["home"] + "_" + df["away"])
    return df


def report(lg, df):
    lines = [f"STEG 1 – {lg}   ({TODAY.date()})", f"Matcher: {len(df)}  säsonger: {df.season.nunique()}"]
    dup = df.duplicated(["date", "home", "away"]).sum()
    lines.append(f"(a) Dubbletter: {dup}  -> {'OK' if dup == 0 else 'FEL'}")

    lines.append("(b) Lagnamn per säsong (lag som bara finns i en säsong kan vara stavfel):")
    teams = pd.concat([df[["season", "home"]].rename(columns={"home": "t"}),
                       df[["season", "away"]].rename(columns={"away": "t"})])
    per_team = teams.groupby("t")["season"].nunique().sort_values()
    lines.append(f"    {len(per_team)} lag totalt. En säsong: {', '.join(per_team[per_team == 1].index) or '-'}")
    bad = [t for t in per_team.index if t != t.strip() or "  " in t]
    lines.append(f"    Namn med konstiga mellanslag: {bad or 'inga'}")

    lines.append("(c) Saknade värden (spelade matcher):")
    played = df[df["date"] < TODAY]
    for c in ["date", "hg", "ag", "hst", "ast", "open_h", "close_h"]:
        n = played[c].isna().sum()
        lines.append(f"    {c:8s} {n:5d} ({n / len(played):.1%})")
    lines.append("    Oddskälla per säsong:")
    src = pd.crosstab(df.season, df.odds_src)
    lines += ["    " + l for l in src.to_string().splitlines()]

    sep = {"open_h", "open_d", "open_a", "close_h", "close_d", "close_a"} <= set(df.columns)
    lines.append(f"(d) Öppnings- och stängningsodds i separata kolumner: {'OK' if sep else 'FEL'}")
    kommande = (df["date"] >= TODAY).sum()
    lines.append(f"Kommande matcher i filen (används bara för prognos): {kommande}")
    return "\n".join(lines)


if __name__ == "__main__":
    for lg in (sys.argv[1] if len(sys.argv) > 1 else "E0").split(","):
        df = build(lg)
        OUT.mkdir(exist_ok=True)
        REPORTS.mkdir(exist_ok=True)
        df.to_csv(OUT / f"{lg}_matches.csv", index=False)
        txt = report(lg, df)
        (REPORTS / f"{lg}_steg1.txt").write_text(txt, encoding="utf-8")
        print(txt)
