"""Läckagetest för xG-variablerna: matchens egen och senare xG får aldrig påverka."""
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from step2_xg import build_xg_features

DATA = Path(__file__).parent / "data"


@pytest.fixture(scope="module")
def setup():
    if not (DATA / "E0_xg.csv").exists():
        pytest.skip("Kör först: python step2_xg.py")
    df = pd.read_csv(DATA / "E0_matches.csv", parse_dates=["date"])
    xg = pd.read_csv(DATA / "E0_xg.csv")
    return df, xg, build_xg_features(df, xg)


@pytest.mark.parametrize("cut", ["2017-03-01", "2021-12-26", "2025-05-01"])
def test_framtida_xg_paverkar_inte(setup, cut):
    df, xg, full = setup
    after = set(df.loc[df["date"] > cut, "match_id"])
    fake = xg.copy()
    m = fake["match_id"].isin(after)
    fake.loc[m, ["npxg_h", "npxg_a"]] = np.random.default_rng(1).uniform(0, 5, (int(m.sum()), 2))
    before = df.loc[df["date"] <= cut, "match_id"]
    pd.testing.assert_frame_equal(build_xg_features(df, fake).loc[before], full.loc[before], check_exact=True)


def test_matchens_egen_xg_anvands_inte(setup):
    df, xg, full = setup
    i = len(xg) // 2
    fake = xg.copy()
    fake.loc[i, ["npxg_h", "npxg_a"]] = [9.0, 0.0]
    mid = xg.loc[i, "match_id"]
    pd.testing.assert_series_equal(build_xg_features(df, fake).loc[mid], full.loc[mid], check_exact=True)
