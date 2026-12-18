"""Hörnodds per lag från Pinnacle (The Odds API), som rättvist pris i fliken Detalj.

Marknaden alternate_team_totals_corners finns bara per match: 1 kredit per match och hämtning.
Hur mycket som hämtas styrs av nivån i ../NIVA.txt (se niva.py). Skydd, i den här ordningen:
  - hörnoddsens egen månadsbudget (nivå 1: 60 krediter)
  - dagens kreditlinje och månadsgränsen i odds_api.py (1X2 går alltid före: det steget körs först)
  - minst 100 krediter ska finnas kvar hos tjänsten
Skriver data/props_odds.csv och data/props_odds_state.json. Kör: python props_odds.py
"""
import json
import os
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import pandas as pd
import requests

import niva
import odds_api

MARKET = "alternate_team_totals_corners"
BOOK = "pinnacle"
COST = 1
FILE = "props_odds.csv"
STATE = "props_odds_state.json"
COLS = ["league", "match_id", "date", "time", "home", "away", "side", "line", "over", "under", "fetched"]
TZ = ZoneInfo("Europe/Stockholm")


def load_state(month):
    f = odds_api.OUT_DIR / STATE
    s = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    return s if s.get("month") == month else {"month": month, "spent": 0, "fetched": {}}


def list_events(key, lg, hours):
    """Kommande matcher med id (gratis anrop)."""
    now = datetime.now(timezone.utc).replace(microsecond=0)
    r = requests.get(f"{odds_api.API}/sports/{odds_api.SPORT[lg]}/events", timeout=30, params={
        "apiKey": key, "commenceTimeFrom": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "commenceTimeTo": (now + timedelta(hours=hours)).strftime("%Y-%m-%dT%H:%M:%SZ")})
    r.raise_for_status()
    return r.json()


def fetch_event(key, lg, event_id):
    r = requests.get(f"{odds_api.API}/sports/{odds_api.SPORT[lg]}/events/{event_id}/odds", timeout=30, params={
        "apiKey": key, "bookmakers": BOOK, "markets": MARKET, "oddsFormat": "decimal"})
    r.raise_for_status()
    return r.json(), int(r.headers.get("x-requests-used", 0)), int(r.headers.get("x-requests-last", 0))


def parse(ev):
    """{lagnamn hos tjänsten: {linje: [över, under]}} för Pinnacle."""
    out = {}
    for b in ev.get("bookmakers", []):
        if b.get("key") != BOOK:
            continue
        for m in b.get("markets", []):
            if m.get("key") != MARKET:
                continue
            for o in m.get("outcomes", []):
                if o.get("point") is None or o.get("name") not in ("Over", "Under"):
                    continue
                pair = out.setdefault(o.get("description"), {}).setdefault(float(o["point"]), [None, None])
                pair[0 if o["name"] == "Over" else 1] = float(o["price"])
    return {t: {l: p for l, p in lines.items() if p[0] and p[1]} for t, lines in out.items()}


def main(today=None):
    today = today or datetime.now(TZ)
    cfg = niva.level()
    key = os.environ.get("ODDS_API_KEY", "").strip()
    if not key:
        return "props_odds: ODDS_API_KEY saknas. Inget hämtat (kostar inget)."
    cap = max(cfg["cap"], odds_api.MAX_PER_MONTH) if cfg["code"] != "1" else odds_api.MAX_PER_MONTH
    line_today = odds_api.allowance(today.date()) if cfg["code"] == "1" else cap
    used, remaining = odds_api.quota(key)
    state = load_state(today.strftime("%Y-%m"))
    f = odds_api.OUT_DIR / FILE
    old = pd.read_csv(f, dtype={"time": str}) if f.exists() else pd.DataFrame(columns=COLS)
    rows, msg, got = [], [], 0
    for lg in cfg["corner_leagues"]:
        try:
            evs = list_events(key, lg, cfg["window_h"])
            match = odds_api.team_matcher(odds_api.known_teams(lg))
        except (requests.RequestException, OSError) as e:
            msg.append(f"{lg}: spelschemat kunde inte läsas ({type(e).__name__})")
            continue
        for e in evs:
            h, a = match(e["home_team"]), match(e["away_team"])
            if not h or not a:
                msg.append(f"{lg}: okänt lag {e['home_team']} – {e['away_team']}")
                continue
            t = datetime.fromisoformat(e["commence_time"].replace("Z", "+00:00")).astimezone(TZ)
            mid = f"{lg}_{t:%Y%m%d}_{h}_{a}"
            last = state["fetched"].get(mid)
            age = odds_api.hours_since(last, today) if last else None
            if last and (cfg["refetch_h"] is None or (age is not None and age < cfg["refetch_h"])):
                continue
            if (state["spent"] + COST > cfg["corner_budget"] or used + COST > min(cap, line_today)
                    or remaining - COST < 100):
                msg.append(f"stopp: krediterna räcker inte i dag (hörnor {state['spent']}/{cfg['corner_budget']}, "
                           f"totalt {used}, dagens linje {line_today:.0f})")
                break
            try:
                ev, seen, spent = fetch_event(key, lg, e["id"])
            except requests.RequestException as ex:
                msg.append(f"{mid}: hämtningen misslyckades ({type(ex).__name__})")
                continue
            spent = max(spent, seen - used, 0)
            used, remaining = used + spent, remaining - spent
            state["spent"] += spent
            state["fetched"][mid] = today.strftime("%Y-%m-%d %H:%M")
            by_team = parse(ev)
            for side, api_name in (("H", e["home_team"]), ("A", e["away_team"])):
                for line, (o, u) in sorted(by_team.get(api_name, {}).items()):
                    rows.append({"league": lg, "match_id": mid, "date": f"{t:%Y-%m-%d}", "time": f"{t:%H:%M}",
                                 "home": h, "away": a, "side": side, "line": line, "over": o, "under": u,
                                 "fetched": today.strftime("%Y-%m-%d %H:%M")})
            got += bool(by_team)
        else:
            continue
        break
    if rows:
        new = pd.DataFrame(rows, columns=COLS)
        old = pd.concat([old[~old["match_id"].isin(new["match_id"])], new], ignore_index=True)
        old.sort_values(["date", "match_id", "side", "line"]).to_csv(f, index=False)
    (odds_api.OUT_DIR / STATE).write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")
    return (f"props_odds: nivå {cfg['code']} ({cfg['name']}), {got} matcher med hörnodds, "
            f"hörnkrediter {state['spent']}/{cfg['corner_budget']} i månaden, totalt använt {used}."
            + ("".join("\n  " + m for m in msg)))


if __name__ == "__main__":
    print(main())
