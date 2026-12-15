"""Test (steg 3): sannolikheter summerar till 1, fair odds = 1/P, och en
säsongs prognos ändras inte om senare säsonger tas bort ur datan."""
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from step3_model import LABELS, season_walk_forward

DATA = Path(__file__).parent / "data"
PRED = DATA / "E0_predictions.csv"
MODELS = ["bas", "poisson", "elo_lr", "full_lr", "lgbm"]


@pytest.fixture(scope="module")
def pred():
    if not PRED.exists():
        pytest.skip("Kör först: python step3_model.py E0")
    return pd.read_csv(PRED)


def test_probs_sum_to_one(pred):
    for n in MODELS:
        p = pred[[f"{n}_{l}" for l in LABELS]].to_numpy()
        assert (p > 0).all() and np.allclose(p.sum(axis=1), 1), n


def test_fair_odds(pred):
    for l in LABELS:
        assert np.allclose(pred[f"fair_{l}"], 1 / pred[f"full_lr_{l}"])


def test_no_future_seasons_used():
    m = pd.read_csv(DATA / "E0_matches.csv", parse_dates=["date"])
    f = pd.read_csv(DATA / "E0_features.csv")
    d = m.merge(f, on="match_id").sort_values(["date", "home"]).reset_index(drop=True)
    d["played"] = True
    d["y"] = np.where(d.hg > d.ag, 0, np.where(d.hg == d.ag, 1, 2))
    d = d[d.season <= 1920]
    cols = [f"{n}_{l}" for n in ["elo_lr", "full_lr", "lgbm"] for l in LABELS]
    full = season_walk_forward(d)
    cut = season_walk_forward(d[d.season <= 1819])
    a = full[full.season == 1819].set_index("match_id")[cols]
    b = cut[cut.season == 1819].set_index("match_id")[cols]
    assert np.allclose(a.loc[b.index].to_numpy(), b.to_numpy())
