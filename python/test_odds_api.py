"""Tester för odds_api.py. Inga riktiga anrop görs (API:et byts ut mot attrapper)."""
import tempfile
from pathlib import Path
import odds_api


def fake(monkeypatch, used, remaining):
    calls = []
    monkeypatch.setenv("ODDS_API_KEY", "test")
    monkeypatch.setattr(odds_api, "quota", lambda key: (used, remaining))
    monkeypatch.setattr(odds_api, "OUT_DIR", Path(tempfile.mkdtemp()))   # skriv aldrig över riktig data

    def fetch(key, lg):
        calls.append(lg)
        return [], used + odds_api.COST_PER_CALL * len(calls)
    monkeypatch.setattr(odds_api, "fetch", fetch)
    return calls


def test_lagen_stoppar_vid_gransen(monkeypatch):
    """Grundregel 6: inget anrop får göra att förbrukningen passerar MAX_PER_MONTH."""
    calls = fake(monkeypatch, used=odds_api.MAX_PER_MONTH - 3, remaining=500 - odds_api.MAX_PER_MONTH + 3)
    txt = odds_api.main(list(odds_api.SPORT))
    assert len(calls) == 1                     # 397 + 2 = 399 ok, nästa skulle bli 401
    assert "STOPP" in txt


def test_inga_anrop_utan_nyckel(monkeypatch):
    monkeypatch.delenv("ODDS_API_KEY", raising=False)
    assert "saknas" in odds_api.main(["E0"])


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
