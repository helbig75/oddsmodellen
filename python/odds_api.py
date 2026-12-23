"""Kommande matcher och odds från The Odds API (gratisnivån).

Kör:  python odds_api.py ALLA        (nyckeln läses från miljövariabeln ODDS_API_KEY)

Skriver data/<LIGA>_api_fixtures.csv i samma format som manual_fixtures, som
step5_drift.py läser in. Rättvist pris = snittet av alla bolag i regionerna se+eu.
Bästa odds = högsta oddset bland svenska bolag (regionen se). Signalen gäller alltså
odds du faktiskt kan spela till.

LAG: PROJEKTET FÅR ALDRIG KOSTA PENGAR (se CLAUDE.md, grundregel 6).
- Bara gratisnivån (500 krediter/mån) används, och inget betalkort registreras.
- Ett anrop kostar 1 kredit per region och marknad. Här: 2 regioner × 1 marknad = 2 per liga.
- Skriptet körs varje morgon men hämtar bara odds för ligor där det lönar sig (se due()):
  ligan har match inom 20 timmar (matchdag), eller oddsen är minst tre dygn gamla och det finns
  match inom åtta dagar. Spelschemat läses från /events, som är gratis.
- Krediterna portioneras ut över månaden (allowance()): så här mycket får vara använt en viss dag.
  Det som sparas en lugn dag finns kvar till helgen. Över/under 2,5 mål hämtas bara på fredagar
  och har en egen pott (20 per fredag).
- Före varje anrop kontrolleras dessutom att förbrukningen stannar under MAX_PER_MONTH (400).
  Annars stoppas körningen. Marginalen på 100 krediter skyddar mot felräkning.
- Endpointerna /sports och /events är gratis. Förbrukningen läses ändå från svaret varje gång,
  så en ändrad prislista hos tjänsten kan aldrig lura spärren.
"""
import calendar
import csv
import difflib
import json
import os
import re
import sys
import unicodedata
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd
import requests

import niva

HERE = Path(__file__).parent
REPORTS = HERE.parent / "reports"
OUT_DIR = HERE / "data"       # testerna pekar om den, så att riktig data aldrig skrivs över
API = "https://api.the-odds-api.com/v4"
REGIONS = "se,eu"            # 2 krediter per liga
COST_PER_CALL = 2
MAX_PER_MONTH = niva.level()["cap"]   # nivå 1 (gratis): 400, hård gräns långt under gratisnivåns 500
SWEDISH = {"atg_se", "betinia_se", "betmgm_se", "betsson", "campobet_se", "expekt_se", "hajper_se",
           "leovegas_se", "mrgreen_se", "nordicbet", "sport888_se", "svenskaspel_se", "unibet_se"}
# Börser räknas inte in i snittet: football-datas Avg, som signalen testades på, är bara spelbolag.
EXCHANGES = {"betfair_ex_eu", "betfair_ex_uk", "betfair_ex_au", "matchbook", "smarkets"}
SHARP = "pinnacle"           # sparas separat för framtida test (kostar inget extra)
DAYS_AHEAD = 8
TOTALS_DAY = 4               # fredag
SOON_H = 20                  # match inom så många timmar = matchdag (oddskörningen går 09:17 UTC)
FRESH_H = 20                 # hämta aldrig samma liga oftare än så
STALE_H = 72                 # utan matchdag: förnya oddsen när de är så här gamla
FLOAT = 40                   # krediter som får användas direkt den 1:a (annars räcker de inte till en helg)
EARLY_BUFFER = 40            # tidiga hämtningar (prio 2) får inte äta av matchdagarnas krediter
STATUS = "api_status.json"   # hinder vid senaste hämtningen, visas i appen (via step5_drift.py)
STATE = "api_state.json"     # när varje ligas odds senast hämtades (läses av step5_drift.py)
MIN_BOOKS_TOTALS = 5         # färre bolag ger inget pålitligt snitt
SPORT = {"E0": "soccer_epl", "E1": "soccer_efl_champ", "SP1": "soccer_spain_la_liga",
         "I1": "soccer_italy_serie_a", "D1": "soccer_germany_bundesliga", "F1": "soccer_france_ligue_one",
         "P1": "soccer_portugal_primeira_liga", "N1": "soccer_netherlands_eredivisie",
         "B1": "soccer_belgium_first_div", "T1": "soccer_turkey_super_league"}
# Namn i The Odds API -> namn i football-data. Övriga matchas automatiskt (likhet).
ALIAS = {
    "Manchester United": "Man United", "Manchester City": "Man City", "Nottingham Forest": "Nott'm Forest",
    "Wolverhampton Wanderers": "Wolves", "Newcastle United": "Newcastle", "Tottenham Hotspur": "Tottenham",
    "Brighton and Hove Albion": "Brighton", "West Ham United": "West Ham", "Leeds United": "Leeds",
    "Sheffield Wednesday": "Sheffield Weds", "Sheffield United": "Sheffield United", "Queens Park Rangers": "QPR",
    "West Bromwich Albion": "West Brom", "Preston North End": "Preston", "Oxford United": "Oxford",
    "Athletic Bilbao": "Ath Bilbao", "Atlético Madrid": "Ath Madrid", "Atletico Madrid": "Ath Madrid",
    "Real Sociedad": "Sociedad", "Celta Vigo": "Celta", "Rayo Vallecano": "Vallecano", "Espanyol": "Espanol",
    "Real Betis": "Betis", "Deportivo Alavés": "Alaves", "Alavés": "Alaves", "Real Oviedo": "Oviedo",
    "Borussia Dortmund": "Dortmund", "Borussia Monchengladbach": "M'gladbach", "Bayer Leverkusen": "Leverkusen",
    "Eintracht Frankfurt": "Ein Frankfurt", "FC St. Pauli": "St Pauli", "1. FC Köln": "FC Koln",
    "1. FC Heidenheim": "Heidenheim", "TSG Hoffenheim": "Hoffenheim", "VfL Wolfsburg": "Wolfsburg",
    "VfB Stuttgart": "Stuttgart", "FSV Mainz 05": "Mainz", "Werder Bremen": "Werder Bremen",
    "Hamburger SV": "Hamburg", "Union Berlin": "Union Berlin", "RB Leipzig": "RB Leipzig",
    "Paris Saint Germain": "Paris SG", "Paris Saint-Germain": "Paris SG", "AS Monaco": "Monaco",
    "Olympique Lyonnais": "Lyon", "Olympique Marseille": "Marseille", "Stade Rennais": "Rennes",
    "Inter Milan": "Inter", "AC Milan": "Milan", "AS Roma": "Roma", "Hellas Verona": "Verona",
    "Sporting Lisbon": "Sp Lisbon", "Sporting CP": "Sp Lisbon", "FC Porto": "Porto", "Sporting Braga": "Sp Braga",
    "Vitória SC": "Guimaraes", "Vitoria Guimaraes": "Guimaraes",
    "Union Saint-Gilloise": "St. Gilloise", "Royal Antwerp": "Antwerp", "Standard Liège": "Standard",
    "Sporting Charleroi": "Charleroi", "Oud-Heverlee Leuven": "Oud-Heverlee Leuven",
    "AZ Alkmaar": "AZ Alkmaar", "Feyenoord": "Feyenoord", "FC Twente": "Twente", "FC Utrecht": "Utrecht",
    "FC Groningen": "Groningen", "Sparta Rotterdam": "Sparta Rotterdam", "NEC Nijmegen": "Nijmegen",
    "Fenerbahçe": "Fenerbahce", "Beşiktaş": "Besiktas", "İstanbul Başakşehir": "Buyuksehyr", "Basaksehir": "Buyuksehyr", "Erzurum BB": "Erzurumspor",
}


def norm(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\b(fc|afc|cf|sc|ac|as|ss|sv|vfl|vfb|tsg|fk|sk|cd|ud|rc|club|de|calcio)\b", " ", s)
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def team_matcher(known):
    """Funktion som översätter ett API-namn till ett football-data-namn, eller None."""
    by_norm = {norm(k): k for k in known}

    def match(name):
        if name in known:
            return name
        if ALIAS.get(name) in known:
            return ALIAS[name]
        n = norm(name)
        if n in by_norm:
            return by_norm[n]
        hit = difflib.get_close_matches(n, list(by_norm), n=1, cutoff=0.75)
        if hit:
            return by_norm[hit[0]]
        for k_norm, k in by_norm.items():        # t.ex. "brentford" i "brentford fc"
            if len(k_norm) >= 4 and (k_norm in n or n in k_norm):
                return k
        return None
    return match


def quota(key):
    """Kvoten läses från gratis-endpointen /sports (kostar inget)."""
    r = requests.get(f"{API}/sports", params={"apiKey": key}, timeout=30)
    r.raise_for_status()
    return int(r.headers.get("x-requests-used", 0)), int(r.headers.get("x-requests-remaining", 0))


def fetch(key, lg, market="h2h"):
    now = datetime.now(timezone.utc).replace(microsecond=0)
    r = requests.get(f"{API}/sports/{SPORT[lg]}/odds", timeout=30, params={
        "apiKey": key, "regions": REGIONS, "markets": market, "oddsFormat": "decimal",
        "commenceTimeFrom": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "commenceTimeTo": (now + timedelta(days=DAYS_AHEAD)).strftime("%Y-%m-%dT%H:%M:%SZ")})
    r.raise_for_status()
    return r.json(), int(r.headers.get("x-requests-used", 0))


def rows(events, match):
    out, missing = [], set()
    tz = ZoneInfo("Europe/Stockholm")
    for ev in events:
        h, a = match(ev["home_team"]), match(ev["away_team"])
        if h is None or a is None or h == a:
            missing |= {n for n, m in ((ev["home_team"], h), (ev["away_team"], a)) if m is None}
            continue
        allp, sep, book, pin = {0: [], 1: [], 2: []}, {0: [], 1: [], 2: []}, {}, None
        for bk in ev.get("bookmakers", []):
            for mk in bk.get("markets", []):
                if mk.get("key") != "h2h":
                    continue
                price = {o["name"]: o["price"] for o in mk["outcomes"]}
                trio = [price.get(ev["home_team"]), price.get("Draw"), price.get(ev["away_team"])]
                if any(p is None or p <= 1 for p in trio):
                    continue
                if bk["key"] == SHARP:
                    pin = trio
                for i, p in enumerate(trio):
                    if bk["key"] not in EXCHANGES:
                        allp[i].append(p)
                    if bk["key"] in SWEDISH:
                        sep[i].append(p)
                        if p > book.get(i, ("", 0))[1]:
                            book[i] = (bk.get("title", bk["key"]).replace(" (SE)", ""), p)
        if len(allp[0]) < 3 or not sep[0]:      # för få bolag för ett pålitligt snitt
            continue
        t = datetime.fromisoformat(ev["commence_time"].replace("Z", "+00:00")).astimezone(tz)
        out.append({"date": t.strftime("%Y-%m-%d"), "time": t.strftime("%H:%M"), "home": h, "away": a,
                    **{f"odds_{k}": round(sum(allp[i]) / len(allp[i]), 3) for i, k in enumerate("hda")},
                    **{f"best_{k}": max(sep[i]) for i, k in enumerate("hda")},
                    **{f"book_{k}": book[i][0] for i, k in enumerate("hda")},
                    **{f"pin_{k}": (pin[i] if pin else None) for i, k in enumerate("hda")},
                    "n_books": len(allp[0]), "n_se": len(sep[0])})
    return out, sorted(missing)


def events(key, lg):
    """Avsparkstider de närmaste dagarna, från gratis-endpointen /events. Ger (tider, använda krediter)."""
    now = datetime.now(timezone.utc).replace(microsecond=0)
    r = requests.get(f"{API}/sports/{SPORT[lg]}/events", timeout=30, params={
        "apiKey": key, "commenceTimeFrom": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "commenceTimeTo": (now + timedelta(days=DAYS_AHEAD)).strftime("%Y-%m-%dT%H:%M:%SZ")})
    r.raise_for_status()
    times = [datetime.fromisoformat(e["commence_time"].replace("Z", "+00:00")) for e in r.json()]
    return times, int(r.headers.get("x-requests-used", 0))


def totals_pot(day):
    """(månadens pott för över/under, potten för fredagarna före 'day')."""
    per = COST_PER_CALL * len(SPORT)
    fridays = [d for d in range(1, calendar.monthrange(day.year, day.month)[1] + 1)
               if day.replace(day=d).weekday() == TOTALS_DAY]
    return per * len(fridays), per * sum(d < day.day for d in fridays)


def allowance(day, totals=False):
    """Så många krediter får vara använda efter dagens 1X2-hämtning (totals=True: efter över/under).
    Växer jämnt över månaden och når aldrig över MAX_PER_MONTH."""
    pot, before = totals_pot(day)
    dim = calendar.monthrange(day.year, day.month)[1]
    a = FLOAT + (MAX_PER_MONTH - pot - FLOAT) * day.day / dim + before
    if totals and day.weekday() == TOTALS_DAY:
        a += COST_PER_CALL * len(SPORT)
    return min(a, MAX_PER_MONTH)


def due(kick_h, age_h):
    """Prio 1 = matchdag, 2 = gamla odds, None = hämta inte. kick_h: timmar till ligans nästa avspark
    (None = ingen match i fönstret). age_h: timmar sedan oddsen hämtades (None = aldrig)."""
    if kick_h is None or (age_h is not None and age_h < FRESH_H):
        return None
    if kick_h <= SOON_H:
        return 1
    return 2 if age_h is None or age_h >= STALE_H else None


def write_status(stamp, problems, used=None):
    """Sparar det som hindrade hämtningen, i klartext. Appen visar raderna för användaren."""
    OUT_DIR.mkdir(exist_ok=True)
    (OUT_DIR / STATUS).write_text(json.dumps({"at": stamp, "used": used, "problems": problems},
                                             ensure_ascii=False, indent=1), encoding="utf-8")


def load_state():
    f = OUT_DIR / STATE
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}


def hours_since(stamp, today):
    try:
        t = datetime.strptime(stamp, "%Y-%m-%d %H:%M").replace(tzinfo=today.tzinfo)
    except (TypeError, ValueError):
        return None
    return (today - t).total_seconds() / 3600


def total_rows(events, match, fetched):
    """Över/under 2,5: snitt av bolagen och bästa svenska odds. Andra mållinjer hoppas över."""
    out, tz = [], ZoneInfo("Europe/Stockholm")
    for ev in events:
        h, a = match(ev["home_team"]), match(ev["away_team"])
        if h is None or a is None or h == a:
            continue
        allp, sep, book = [[], []], [[], []], ["", ""]
        for bk in ev.get("bookmakers", []):
            for mk in bk.get("markets", []):
                if mk.get("key") != "totals":
                    continue
                price = {o["name"]: o["price"] for o in mk["outcomes"] if o.get("point") == 2.5}
                pair = [price.get("Over"), price.get("Under")]
                if any(p is None or p <= 1 for p in pair):
                    continue
                for i, p in enumerate(pair):
                    if bk["key"] not in EXCHANGES:
                        allp[i].append(p)
                    if bk["key"] in SWEDISH and (not sep[i] or p > max(sep[i])):
                        book[i] = bk.get("title", bk["key"]).replace(" (SE)", "")
                    if bk["key"] in SWEDISH:
                        sep[i].append(p)
        if len(allp[0]) < MIN_BOOKS_TOTALS or not sep[0]:
            continue
        t = datetime.fromisoformat(ev["commence_time"].replace("Z", "+00:00")).astimezone(tz)
        out.append({"date": t.strftime("%Y-%m-%d"), "time": t.strftime("%H:%M"), "home": h, "away": a,
                    "avg_o": round(sum(allp[0]) / len(allp[0]), 3), "avg_u": round(sum(allp[1]) / len(allp[1]), 3),
                    "best_o": max(sep[0]), "best_u": max(sep[1]), "book_o": book[0], "book_u": book[1],
                    "n_books": len(allp[0]), "fetched": fetched})
    return out


def write_csv(path, cols, rows_):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows_)


def known_teams(lg):
    hist = pd.read_csv(HERE / "data" / f"{lg}_matches.csv", usecols=["season", "home", "away"])
    hist = hist[hist["season"] >= sorted(hist["season"].unique())[-2]]   # lag från de två senaste säsongerna
    return set(hist["home"]) | set(hist["away"])


def main(leagues, today=None):
    today = today or datetime.now(ZoneInfo("Europe/Stockholm"))
    key = os.environ.get("ODDS_API_KEY", "").strip()
    stamp = today.strftime("%Y-%m-%d %H:%M")
    if not key:
        write_status(stamp, ["Nyckeln till oddstjänsten saknas, så inga nya odds kan hämtas."])
        return "ODDS_API_KEY saknas. Inga odds hämtades (kostar inget)."
    used, remaining = quota(key)
    stop, wait, net, unknown = [], [], [], []
    lines = [f"Kvot före: använt {used}, kvar {remaining}. Gräns i projektet: {MAX_PER_MONTH}/mån. "
             f"Får vara använt i dag: {allowance(today.date()):.0f}."]
    state = load_state()
    plan, has_match = [], set()
    for lg in leagues:                           # gratis: spelschemat avgör vilka ligor som är värda krediter
        try:
            times, seen = events(key, lg)
        except requests.RequestException as e:
            lines.append(f"{lg}: spelschemat kunde inte läsas ({type(e).__name__}). Inget hämtat.")
            net.append(lg)
            continue
        remaining, used = remaining - max(seen - used, 0), max(used, seen)
        kick = min(((t - today).total_seconds() / 3600 for t in times), default=None)
        age = hours_since(state.get(lg), today)
        prio = due(kick, age)
        if kick is not None:
            has_match.add(lg)
        if prio:
            plan.append((prio, kick, lg))
        else:
            lines.append(f"{lg}: hoppas över (" + ("ingen match inom 8 dagar" if kick is None else
                         f"nästa match om {kick:.0f} h, oddsen {age:.0f} h gamla") + ").")
    for prio, kick, lg in sorted(plan):          # matchdag först, närmast avspark först
        # LAG: aldrig överskrida gränsen. Räkna med full kostnad innan anropet görs.
        if used + COST_PER_CALL > MAX_PER_MONTH or remaining - COST_PER_CALL < 100:
            lines.append(f"{lg}: STOPP – månadens gräns nådd ({used} använt). Inget hämtat.")
            stop.append(lg)
            continue
        if used + COST_PER_CALL > allowance(today.date()) - (EARLY_BUFFER if prio == 2 else 0):
            lines.append(f"{lg}: väntar – dagens krediter är slut ({used} använt, prio {prio}).")
            if prio == 1:
                wait.append(lg)
            continue
        known = known_teams(lg)
        try:
            events_, used_after = fetch(key, lg)
        except requests.RequestException as e:
            lines.append(f"{lg}: oddsen kunde inte hämtas ({type(e).__name__}).")
            net.append(lg)
            continue
        spent = max(used_after - used, 0)
        used, remaining = used + spent, remaining - spent
        out, missing = rows(events_, team_matcher(known))
        f = OUT_DIR / f"{lg}_api_fixtures.csv"
        cols = ["date", "time", "home", "away", "odds_h", "odds_d", "odds_a", "best_h", "best_d", "best_a",
                "book_h", "book_d", "book_a", "pin_h", "pin_d", "pin_a", "n_books", "n_se"]
        write_csv(f, cols, out)
        state[lg] = stamp
        if missing:
            unknown.append(f"{lg}: {', '.join(missing)}")
        lines.append(f"{lg}: {len(out)} matcher (prio {prio})" + (f" | okända lag: {missing}" if missing else ""))
    if today.weekday() == TOTALS_DAY:
        for lg in leagues:
            if lg not in has_match:
                continue
            if (used + COST_PER_CALL > MAX_PER_MONTH or remaining - COST_PER_CALL < 100
                    or used + COST_PER_CALL > allowance(today.date(), totals=True)):
                lines.append(f"{lg} över/under: hoppas över, krediterna sparas till 1X2 ({used} använt).")
                continue
            try:
                events_, used_after = fetch(key, lg, "totals")
            except requests.RequestException as e:
                lines.append(f"{lg} över/under: kunde inte hämtas ({type(e).__name__}).")
                continue
            spent = max(used_after - used, 0)
            used, remaining = used + spent, remaining - spent
            out = total_rows(events_, team_matcher(known_teams(lg)), stamp)
            write_csv(OUT_DIR / f"{lg}_api_totals.csv",
                      ["date", "time", "home", "away", "avg_o", "avg_u", "best_o", "best_u",
                       "book_o", "book_u", "n_books", "fetched"], out)
            lines.append(f"{lg} över/under: {len(out)} matcher")
    (OUT_DIR / STATE).write_text(json.dumps(state, indent=1), encoding="utf-8")
    problems = []
    if stop:
        problems.append(f"Månadens gratiskrediter hos oddstjänsten är slut. Nya odds hämtas igen den 1:a. "
                        f"Berörda ligor: {', '.join(stop)}.")
    if wait:
        problems.append(f"Dagens krediter räckte inte till alla ligor med match i dag. Äldre odds visas för: "
                        f"{', '.join(wait)}.")
    if net:
        problems.append(f"Oddstjänsten svarade inte för: {', '.join(net)}. Äldre odds visas tills nästa hämtning.")
    if unknown:
        problems.append(f"Matcher saknas eftersom lagnamn inte kändes igen ({'; '.join(unknown)}).")
    write_status(stamp, problems, used)
    lines.append(f"Kvot efter: använt {used}.")
    return "\n".join(lines)


def redact(text, key=None):
    """Tar bort API-nyckeln ur en text. Felmeddelanden från requests innehåller hela adressen,
    med ?apiKey=..., och rapporten checkas in i det publika repot."""
    text = re.sub(r"(apiKey=)[^&\s'\"]+", r"\1***", str(text))
    return text.replace(key, "***") if key else text


def run(leagues):
    """Kör main() och skriver reports/odds_api.txt. Ett fel stoppar inte resten av körningen."""
    now = lambda: datetime.now(ZoneInfo("Europe/Stockholm")).strftime("%Y-%m-%d %H:%M")
    try:
        txt = f"{now()}\n" + main(leagues)
    except Exception as e:      # noqa: BLE001 – hindret ska synas i appen, och resten av körningen ska gå
        txt = f"{now()}\nFEL {type(e).__name__}: {e}"
        write_status(now(), [f"Hämtningen av odds misslyckades ({type(e).__name__}). "
                             "Äldre odds visas tills nästa hämtning."])
    txt = redact(txt, os.environ.get("ODDS_API_KEY", "").strip())
    REPORTS.mkdir(exist_ok=True)
    (REPORTS / "odds_api.txt").write_text(txt, encoding="utf-8")
    return txt


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    arg = sys.argv[1] if len(sys.argv) > 1 else "ALLA"
    print(run(list(SPORT) if arg.upper() == "ALLA" else arg.split(",")))
