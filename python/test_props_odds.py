"""Tester för hörnoddsen (props_odds.py) och nivåvalet (niva.py). Inga riktiga anrop, ingen riktig data rörs."""
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

import niva
import odds_api
import props_odds

NOW = datetime(2026, 12, 18, 8, 0, tzinfo=ZoneInfo("Europe/Stockholm"))


def fake(monkeypatch, tmp_path, used, remaining=None, n=12, level="1"):
    calls = []
    f = tmp_path / "NIVA.txt"
    f.write_text(f"# test\n{level}\n", encoding="utf-8")
    monkeypatch.setattr(niva, "FILE", f)
    monkeypatch.setattr(odds_api, "OUT_DIR", tmp_path)
    monkeypatch.setenv("ODDS_API_KEY", "test")
    monkeypatch.setattr(odds_api, "quota", lambda k: (used, 500 - used if remaining is None else remaining))
    monkeypatch.setattr(odds_api, "known_teams", lambda lg: {f"Lag{i}" for i in range(2 * n)})
    evs = [{"id": str(i), "home_team": f"Lag{2 * i}", "away_team": f"Lag{2 * i + 1}",
            "commence_time": (NOW + timedelta(hours=5 + i)).astimezone(ZoneInfo("UTC")).strftime("%Y-%m-%dT%H:%M:%SZ")}
           for i in range(n)]
    monkeypatch.setattr(props_odds, "list_events", lambda k, lg, h: evs)

    def fetch_event(k, lg, eid):
        calls.append(eid)
        e = evs[int(eid)]
        out = [{"name": nm, "description": t, "point": 4.5, "price": p}
               for t in (e["home_team"], e["away_team"]) for nm, p in (("Over", 1.9), ("Under", 1.9))]
        return ({"bookmakers": [{"key": "pinnacle", "markets": [{"key": props_odds.MARKET, "outcomes": out}]}]},
                used + len(calls), 1)
    monkeypatch.setattr(props_odds, "fetch_event", fetch_event)
    return calls


def test_default_level_is_free(tmp_path):
    assert niva.code(tmp_path / "saknas.txt") == "1"
    f = tmp_path / "n.txt"
    f.write_text("# kommentar\nfelskrivet\n", encoding="utf-8")
    assert niva.code(f) == "1"
    f.write_text("x\n", encoding="utf-8")
    assert niva.code(f) == "X"
    assert niva.LEVELS["1"]["cap"] == 400 and niva.LEVELS["1"]["corner_budget"] <= 60


def test_fetches_once_and_writes(monkeypatch, tmp_path):
    calls = fake(monkeypatch, tmp_path, used=100, n=3)
    props_odds.main(NOW)
    assert len(calls) == 3
    import pandas as pd
    d = pd.read_csv(tmp_path / props_odds.FILE)
    assert len(d) == 6 and set(d["side"]) == {"H", "A"} and d["line"].eq(4.5).all()
    props_odds.main(NOW + timedelta(hours=10))            # nivå 1: aldrig samma match två gånger
    assert len(calls) == 3


def test_never_passes_limits(monkeypatch, tmp_path):
    """Grundregel 6: varken månadsgränsen, dagens linje eller hörnbudgeten får passeras."""
    calls = fake(monkeypatch, tmp_path, used=399, n=5)                 # månadsgränsen 400
    props_odds.main(NOW)
    assert len(calls) <= 1
    line = int(odds_api.allowance(NOW.date()))
    calls = fake(monkeypatch, tmp_path, used=line - 2, n=8)            # dagens linje: 1X2 går före
    (tmp_path / props_odds.STATE).unlink(missing_ok=True)
    props_odds.main(NOW)
    assert len(calls) <= 2
    calls = fake(monkeypatch, tmp_path, used=10, n=80)                 # hörnbudgeten
    (tmp_path / props_odds.STATE).unlink(missing_ok=True)
    props_odds.main(NOW.replace(day=28))
    assert len(calls) <= niva.LEVELS["1"]["corner_budget"]
    calls = fake(monkeypatch, tmp_path, used=10, remaining=100, n=5)   # för lite kvar hos tjänsten
    (tmp_path / props_odds.STATE).unlink(missing_ok=True)
    props_odds.main(NOW)
    assert calls == []


def test_no_key_costs_nothing(monkeypatch, tmp_path):
    calls = fake(monkeypatch, tmp_path, used=0)
    monkeypatch.delenv("ODDS_API_KEY")
    assert "saknas" in props_odds.main(NOW) and calls == []
