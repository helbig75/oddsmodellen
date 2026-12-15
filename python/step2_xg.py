"""xG-variabler (E0) från Understat.

Kör:  python step2_xg.py
Läser data/raw/xg/epl_shot_data.rds (Understats skott, öppen kopia från
github.com/JaseZiv/worldfootballR_data, release "understat_shots") och data/E0_matches.csv.
Skriver data/E0_xg.csv (xG per match) och data/E0_xg_features.csv.

xG = non-penalty xG (straffar borträknade, de är mest slump i vem som får dem).
Variabler (hemma − borta), bara från matcher FÖRE matchdagen, samma dagsregel som steg 2:
- xg_form: snitt av (xG för − xG mot) senaste 6 matcherna
- xg_long: exponentiellt viktat snitt av samma sak (vikt 0,1 per ny match, ~ senaste 20),
           krymps 20 % mot noll vid ny säsong. Uppflyttade lag startar på −0,5.
Datan täcker 2014/15 till de första omgångarna 2025/26. Matcher utan xG uppdaterar inget,
så variablerna blir inaktuella efter det – jämför bara där `xg_fresh` = 1.
"""
from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent
D0 = pd.Timestamp("2015-01-01")
XG_FEATURES = ["xg_form", "xg_long"]
NAMES = {"Manchester City": "Man City", "Manchester United": "Man United", "Newcastle United": "Newcastle",
         "Nottingham Forest": "Nott'm Forest", "West Bromwich Albion": "West Brom",
         "Wolverhampton Wanderers": "Wolves", "Queens Park Rangers": "QPR"}


def load_xg(matches):
    import pyreadr
    s = list(pyreadr.read_r(HERE / "data" / "raw" / "xg" / "epl_shot_data.rds").values())[0]
    s = s[s["situation"] != "Penalty"].copy()
    s["xg"] = s["xG"].astype(float)
    s["h_a"] = s["h_a"].fillna(s["home_away"])   # kolumnen bytte namn från 2022/23
    g = s.groupby(["match_id", "h_a"])["xg"].sum().unstack(fill_value=0.0)
    info = s.groupby("match_id")[["date", "home_team", "away_team"]].first()
    x = info.join(g).rename(columns={"h": "npxg_h", "a": "npxg_a"})
    x["date"] = pd.to_datetime(x["date"]).dt.normalize()
    x["home"] = x["home_team"].replace(NAMES)
    x["away"] = x["away_team"].replace(NAMES)
    x = x[x["date"] >= matches["date"].min() - pd.Timedelta(days=3)].reset_index()
    m = matches[["match_id", "date", "home", "away"]]
    # samma lagpar möts hemma en gång per säsong; datum kan skilja en dag (tidszon)
    out = m.merge(x, on=["home", "away"], suffixes=("", "_u"))
    out = out[(out["date"] - out["date_u"]).abs() <= pd.Timedelta(days=3)]
    assert out["match_id"].is_unique and out["match_id_u"].is_unique
    lost = x[~x["match_id"].isin(out["match_id_u"])]
    return out[["match_id", "npxg_h", "npxg_a"]], lost


def build_xg_features(df, xg):
    """df = matcher (steg 1), xg = match_id, npxg_h, npxg_a. En rad per match."""
    df = df.sort_values(["date", "home"]).reset_index(drop=True)
    xg = xg.set_index("match_id")
    hist, ew, last, seen, rows = {}, {}, {}, 0, []
    last_xg_day = None
    for date, day in df.groupby("date", sort=True):
        d = (date - D0).days
        for t in pd.unique(day[["home", "away"]].to_numpy().ravel()):
            if t not in hist:
                hist[t], ew[t] = [], (-0.5 if seen > 300 else 0.0)
            elif t in last and d - last[t] > 50:
                ew[t] *= 0.8
        for m in day.itertuples():
            def form(t):
                g = hist[t][-6:]
                return sum(g) / len(g) if len(g) >= 3 else 0.0
            fresh = last_xg_day is not None and d - last_xg_day <= 60
            rows.append({"match_id": m.match_id, "xg_form": form(m.home) - form(m.away),
                         "xg_long": ew[m.home] - ew[m.away], "xg_fresh": int(fresh)})
        for m in day.itertuples():             # uppdatera först när hela dagen har variabler
            if m.match_id in xg.index:
                h, a = xg.loc[m.match_id, ["npxg_h", "npxg_a"]]
                for t, v in ((m.home, h - a), (m.away, a - h)):
                    hist[t].append(v)
                    ew[t] = 0.9 * ew[t] + 0.1 * v
                last_xg_day = d
            if not pd.isna(m.hg):
                seen += 1
                last[m.home] = last[m.away] = d
    return pd.DataFrame(rows).set_index("match_id")


if __name__ == "__main__":
    df = pd.read_csv(HERE / "data" / "E0_matches.csv", parse_dates=["date"])
    xg, lost = load_xg(df)
    xg.to_csv(HERE / "data" / "E0_xg.csv", index=False)
    print(f"xG kopplat till {len(xg)} av {len(df)} matcher. Ej kopplade Understat-matcher: {len(lost)}")
    if len(lost):
        print(lost[["date", "home", "away"]].head(10).to_string())
    f = build_xg_features(df, xg)
    f.to_csv(HERE / "data" / "E0_xg_features.csv")
    print(f"{int(f['xg_fresh'].sum())} matcher med färska xG-variabler")
    print(f[XG_FEATURES].describe().round(3).to_string())
