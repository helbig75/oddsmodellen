"""Läckagetest (steg 2): variablerna för match X ska vara identiska
oavsett vad som finns i datan efter X.

Kör:  python -m pytest -q
"""
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from step2_features import build_features

DATA = Path(__file__).parent / "data" / "E0_matches.csv"


@pytest.fixture(scope="module")
def df():
    if not DATA.exists():
        pytest.skip("Kör först: python step1_data.py E0")
    return pd.read_csv(DATA, parse_dates=["date"])


@pytest.fixture(scope="module")
def full(df):
    return build_features(df)


# Kapdatum mitt i olika säsonger
CUTS = ["2016-03-01", "2019-12-26", "2023-05-01", "2026-10-01"]


@pytest.mark.parametrize("cut", CUTS)
def test_kapad_data_ger_samma_variabler(df, full, cut):
    """Ta bort alla matcher efter kapdatum: variablerna fram till dess ska inte ändras."""
    part = df[df["date"] <= cut]
    cut_feats = build_features(part)
    assert len(cut_feats) == len(part)
    pd.testing.assert_frame_equal(cut_feats, full.loc[cut_feats.index], check_exact=True)


@pytest.mark.parametrize("cut", CUTS)
def test_framtida_resultat_paverkar_inte(df, full, cut):
    """Byt ut alla resultat, skott och odds efter kapdatum mot slump: inget före ska ändras."""
    rng = np.random.default_rng(1)
    fake = df.copy()
    after = fake["date"] > cut
    n = int(after.sum())
    for c in ["hg", "ag", "hst", "ast"]:
        fake.loc[after, c] = rng.integers(0, 8, n)
    for c in ["open_h", "open_d", "open_a", "close_h", "close_d", "close_a"]:
        fake.loc[after, c] = rng.uniform(1.2, 15, n)
    before = df.loc[df["date"] <= cut, "match_id"]
    pd.testing.assert_frame_equal(build_features(fake).loc[before], full.loc[before], check_exact=True)


def test_matchens_egna_resultat_och_stangningsodds_anvands_inte(df, full):
    """Ändra resultat och stängningsodds för en enda match: dess egna variabler ska vara lika."""
    i = len(df) // 2
    fake = df.copy()
    fake.loc[i, ["hg", "ag", "hst", "ast"]] = [9, 0, 20, 0]
    fake.loc[i, ["close_h", "close_d", "close_a"]] = [1.01, 30, 50]
    mid = df.loc[i, "match_id"]
    pd.testing.assert_series_equal(build_features(fake).loc[mid], full.loc[mid], check_exact=True)
