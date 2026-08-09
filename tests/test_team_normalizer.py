import pytest
from fantasy_platform.transformations.team_normalizer import(
    normalize_espn_team,
    normalize_sleeper_team,
    normalize_yahoo_team,
    normalize_team
)

def test_normalize_espn_team():
    team = {
        "id": "1",
        "displayName": "San Francisco",
        "abbreviation": "SF",
    }

    result = normalize_espn_team(team)

    assert result.team_id == "1"
    assert result.team_name == "San Francisco"
    assert result.abbreviation == "SF"
    assert result.league == "NFL"

def test_normalize_sleeper_team():
    team = {
        "team_id": "1",
        "name": "San Francisco",
        "abbr": "SF",
    }

    result = normalize_sleeper_team(team)

    assert result.team_id == "1"
    assert result.team_name == "San Francisco"
    assert result.abbreviation == "SF"
    assert result.league == "NFL"

def test_normalize_yahoo_team():
    team = {
        "team_key": "1",
        "name": "San Francisco",
        "team_abbr": "SF"
    }

    result = normalize_yahoo_team(team)

    assert result.team_id == "1"
    assert result.team_name == "San Francisco"
    assert result.abbreviation == "SF"
    assert result.league == "NFL"

def test_normalize_team_dispatches_espn():
    team = {
        "id": "1",
        "displayName": "San Francisco",
        "abbreviation": "SF"
    }

    result = normalize_team(team, "espn")

    assert result.team_id == "1"
    assert result.team_name == "San Francisco"
    assert result.abbreviation == "SF"

def test_normalize_team_rejects_unsupported_source():
    team = {
        "id": "1",
        "displayName": "Kansas City",
        "abbreviation": "KC",
    }

    with pytest.raises(ValueError):
        normalize_team(team, "unknown")