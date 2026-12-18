"""Nivå för oddshämtningen: 1 = gratis, X = medel, 2 = max. Väljs i ../NIVA.txt."""
from pathlib import Path

FILE = Path(__file__).parent.parent / "NIVA.txt"
ALL = ["E0", "E1", "SP1", "I1", "D1", "F1", "P1", "N1", "B1", "T1"]
LEVELS = {
    # cap = högsta antal krediter per månad totalt. corner_budget = därav högst så många till hörnodds.
    # window_h = hämta hörnodds när avspark är inom så många timmar. refetch_h = förnya efter så många
    # timmar (None = bara en gång per match).
    "1": {"name": "Gratis", "price": "0 kr", "cap": 400, "corner_leagues": ["E0"], "corner_budget": 60,
          "window_h": 36, "refetch_h": None},
    "X": {"name": "Medel", "price": "30 dollar/mån", "cap": 18000, "corner_leagues": ALL,
          "corner_budget": 4000, "window_h": 96, "refetch_h": 20},
    "2": {"name": "Max", "price": "59 dollar/mån", "cap": 90000, "corner_leagues": ALL,
          "corner_budget": 30000, "window_h": 168, "refetch_h": 6},
}


def code(path=None):
    """Vald nivå. Saknas filen eller är den felskriven gäller alltid gratisnivån."""
    try:
        rows = [r.strip() for r in (path or FILE).read_text(encoding="utf-8").splitlines()]
        rows = [r for r in rows if r and not r.startswith("#")]
        c = rows[-1].upper() if rows else "1"
    except OSError:
        c = "1"
    return c if c in LEVELS else "1"


def level(path=None):
    c = code(path)
    return {"code": c, **LEVELS[c]}
