"""Tester för step1_data.py (inga nätverksanrop)."""
import pandas as pd

from step1_data import tidy


def test_avspark_i_svensk_tid():
    """football-data anger brittisk tid. Appen visar svensk tid och döljer matcher vid avspark,
    så 20:00 i London ska bli 21:00 (vinter) och 15:00 ska bli 16:00 (sommar)."""
    raw = pd.DataFrame({"Date": ["21/12/2026", "15/08/2026", "16/08/2026"], "Time": ["20:00", "15:00", None],
                        "HomeTeam": ["Chelsea", "Arsenal", "Leeds"], "AwayTeam": ["Aston Villa", "Wolves", "Fulham"]})
    out = tidy(raw, "2627")
    assert list(out["time"][:2]) == ["21:00", "16:00"]
    assert pd.isna(out["time"].iloc[2])
    assert list(out["date"].dt.strftime("%Y-%m-%d")) == ["2026-12-21", "2026-08-15", "2026-08-16"]
