"""Tester för odds_api.py. Inga riktiga anrop görs (API:et byts ut mot attrapper)."""
import tempfile
from pathlib import Path
import odds_api
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

NOW = datetime(2027, 3, 13, 7, 0, tzinfo=ZoneInfo("Europe/Stockholm"))     # en lördag


def fake(monkeypatch, used, remaining, kick_h=5, state=None, allow=None):
    """Attrapper: alla ligor har match om kick_h timmar. Returnerar listan över betalda anrop."""
    calls = []
    out = Path(tempfile.mkdtemp())                                       # skriv aldrig över riktig data
    if state:
        (out / odds_api.STATE).write_text(odds_api.json.dumps(state), encoding="utf-8")
    monkeypatch.setenv("ODDS_API_KEY", "test")
    monkeypatch.setattr(odds_api, "quota", lambda key: (used, remaining))
    monkeypatch.setattr(odds_api, "OUT_DIR", out)
    monkeypatch.setattr(odds_api, "known_teams", lambda lg: set())
    monkeypatch.setattr(odds_api, "events", lambda key, lg: (
        [] if kick_h is None else [NOW + timedelta(hours=kick_h)], used + odds_api.COST_PER_CALL * len(calls)))
    if allow is not None:
        monkeypatch.setattr(odds_api, "allowance", lambda day, totals=False: allow)

    def fetch(key, lg, market="h2h"):
        calls.append((lg, market))
        return [], used + odds_api.COST_PER_CALL * len(calls)
    monkeypatch.setattr(odds_api, "fetch", fetch)
    return calls


def test_lagen_stoppar_vid_gransen(monkeypatch):
    """Grundregel 6: inget anrop får göra att förbrukningen passerar MAX_PER_MONTH, även om
    portioneringen skulle räkna fel."""
    calls = fake(monkeypatch, used=odds_api.MAX_PER_MONTH - 3, remaining=500 - odds_api.MAX_PER_MONTH + 3,
                 allow=10 ** 6)
    txt = odds_api.main(list(odds_api.SPORT), NOW)
    assert len(calls) == 1                     # 397 + 2 = 399 ok, nästa skulle bli 401
    assert "STOPP" in txt


def test_portioneringen_haller_alla_manader():
    """Dagens tillåtna förbrukning växer över månaden och når aldrig över gränsen."""
    for year in (2027, 2028):
        for month in range(1, 13):
            prev = 0
            for d in range(1, odds_api.calendar.monthrange(year, month)[1] + 1):
                for totals in (False, True):
                    a = odds_api.allowance(date(year, month, d), totals)
                    assert prev <= a <= odds_api.MAX_PER_MONTH < 500
                    prev = a
            assert odds_api.allowance(date(year, month, 1)) >= 2 * len(odds_api.SPORT) * odds_api.COST_PER_CALL


def test_varsta_manaden_haller_gransen(monkeypatch):
    """Match i alla ligor varje dag en hel månad: förbrukningen följer portioneringen."""
    used = 0
    for d in range(1, 32):
        day = NOW.replace(day=d)
        calls = fake(monkeypatch, used=used, remaining=500 - used)
        odds_api.main(list(odds_api.SPORT), day)
        used += odds_api.COST_PER_CALL * len(calls)
        assert used <= odds_api.allowance(day.date(), totals=True) <= odds_api.MAX_PER_MONTH
    assert used > 300                          # krediterna används, de ligger inte oanvända


def test_bara_ligor_som_behover_hamtas(monkeypatch):
    lgs = list(odds_api.SPORT)
    assert fake(monkeypatch, 0, 500, kick_h=None) == [] and odds_api.main(lgs, NOW)      # inga matcher
    assert odds_api.due(5, None) == 1 and odds_api.due(5, 30) == 1 and odds_api.due(5, 3) is None
    assert odds_api.due(100, 30) is None and odds_api.due(100, 80) == 2 and odds_api.due(None, None) is None
    fresh = {lg: (NOW - timedelta(hours=2)).strftime("%Y-%m-%d %H:%M") for lg in lgs}
    calls = fake(monkeypatch, 0, 500, state=fresh)
    odds_api.main(lgs, NOW)
    assert calls == []                         # nyss hämtat: en extra körning kostar ingenting
    calls = fake(monkeypatch, 0, 500, kick_h=100, allow=odds_api.EARLY_BUFFER + 4)
    odds_api.main(lgs, NOW)
    assert len(calls) == 2                     # tidiga hämtningar rör inte matchdagarnas buffert
    assert set(odds_api.load_state()) == {lg for lg, _ in calls}


def test_inga_anrop_utan_nyckel(monkeypatch):
    monkeypatch.delenv("ODDS_API_KEY", raising=False)
    monkeypatch.setattr(odds_api, "OUT_DIR", Path(tempfile.mkdtemp()))
    assert "saknas" in odds_api.main(["E0"])
    assert "saknas" in status()["problems"][0]          # hindret skrivs ut i appen


def status():
    return odds_api.json.loads((odds_api.OUT_DIR / odds_api.STATUS).read_text(encoding="utf-8"))


def test_hinder_skrivs_ut(monkeypatch):
    lgs = list(odds_api.SPORT)
    fake(monkeypatch, 0, 500)
    odds_api.main(lgs, NOW)
    assert status()["problems"] == []                   # allt hämtat: inget att visa
    fake(monkeypatch, used=odds_api.MAX_PER_MONTH - 3, remaining=103, allow=10 ** 6)
    odds_api.main(lgs, NOW)
    assert "slut" in status()["problems"][0]
    fake(monkeypatch, 0, 500, allow=4)
    odds_api.main(lgs, NOW)
    assert "räckte inte" in status()["problems"][0]

    def broken(key, lg, market="h2h"):
        raise odds_api.requests.ConnectionError("nere")
    fake(monkeypatch, 0, 500)
    monkeypatch.setattr(odds_api, "fetch", broken)
    odds_api.main(lgs, NOW)
    assert any("svarade inte" in x for x in status()["problems"])


def test_gransen_ligger_under_gratisnivan():
    assert odds_api.MAX_PER_MONTH <= 400 and odds_api.COST_PER_CALL == 2 and odds_api.REGIONS == "se,eu"


def test_basta_odds_bara_fran_svenska_bolag():
    ev = [{"commence_time": "2026-12-19T15:00:00Z", "home_team": "Arsenal", "away_team": "Everton",
           "bookmakers": [{"key": k, "markets": [{"key": "h2h", "outcomes": [
               {"name": "Arsenal", "price": p}, {"name": "Draw", "price": 4.0}, {"name": "Everton", "price": 6.0}]}]}
               for k, p in [("pinnacle", 1.70), ("unibet_se", 1.60), ("betsson", 1.62), ("williamhill", 1.55)]]}]
    out, missing = odds_api.rows(ev, odds_api.team_matcher({"Arsenal", "Everton"}))
    assert missing == [] and out[0]["best_h"] == 1.62     # inte Pinnacles 1,70
    assert abs(out[0]["odds_h"] - (1.70 + 1.60 + 1.62 + 1.55) / 4) < 0.01


def test_borser_utanfor_snittet_och_pinnacle_sparas():
    ev = [{"commence_time": "2026-12-19T15:00:00Z", "home_team": "Arsenal", "away_team": "Everton",
           "bookmakers": [{"key": k, "markets": [{"key": "h2h", "outcomes": [
               {"name": "Arsenal", "price": p}, {"name": "Draw", "price": 4.0}, {"name": "Everton", "price": 6.0}]}]}
               for k, p in [("pinnacle", 1.70), ("unibet_se", 1.60), ("betsson", 1.62),
                            ("williamhill", 1.55), ("betfair_ex_eu", 1.80)]]}]
    out, _ = odds_api.rows(ev, odds_api.team_matcher({"Arsenal", "Everton"}))
    assert abs(out[0]["odds_h"] - (1.70 + 1.60 + 1.62 + 1.55) / 4) < 0.01     # börsens 1,80 räknas inte
    assert out[0]["pin_h"] == 1.70 and out[0]["n_books"] == 4


def test_nyckeln_hamnar_aldrig_i_rapporten(monkeypatch, tmp_path):
    """reports/odds_api.txt checkas in i det publika repot. Ett HTTP-fel från requests har hela
    adressen med ?apiKey=... i texten, så nyckeln får inte följa med in i rapporten."""
    key = "abcdef0123456789abcdef0123456789"
    monkeypatch.setenv("ODDS_API_KEY", key)
    monkeypatch.setattr(odds_api, "OUT_DIR", tmp_path)
    monkeypatch.setattr(odds_api, "REPORTS", tmp_path)

    def quota(k):
        r = odds_api.requests.Response()
        r.status_code, r.reason, r.url = 401, "Unauthorized", f"{odds_api.API}/sports?apiKey={k}"
        r.raise_for_status()
    monkeypatch.setattr(odds_api, "quota", quota)
    txt = odds_api.run(["E0"])
    saved = (tmp_path / "odds_api.txt").read_text(encoding="utf-8")
    assert "FEL HTTPError" in saved and "401" in saved
    assert key not in saved and key not in txt
    assert key not in (tmp_path / odds_api.STATUS).read_text(encoding="utf-8")
