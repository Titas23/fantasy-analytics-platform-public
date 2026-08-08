from fantasy_platform.transformations.player_normalizer import(
    normalize_espn_player,
    normalize_sleeper_player,
    normalize_yahoo_player
)

def test_normalize_espn_player():
    player = {
        "athlete_id": "123",
        "displayName": "Patrick Mahomes",
        "position": {
            "abbreviation": "QB"
        },
        "team": "KC",
    }

    result = normalize_espn_player(player)

    assert result.player_id == "123"
    assert result.player_name == 'Patrick Mahomes'
    assert result.position == "QB"
    assert result.team_id == "KC"
    assert result.league == "NFL"

def test_normalize_sleeper_player():
    player = {
        "player_id": "456",
        "first_name": "Josh",
        "last_name": "Allen",
        "pos": "QB",
        "team": "BUF",
    }

    result = normalize_sleeper_player(player)

    assert result.player_id == "456"
    assert result.player_name == "Josh Allen"
    assert result.position == "QB"
    assert result.team_id == "BUF"
    assert result.league == "NFL"


def test_normalize_yahoo_player():
    player = {
        "id": "789",
        "full_name": "Ja'Marr Chase",
        "eligible_positions": ["WR"],
        "team_abbreviation": "CIN",
    }

    result = normalize_yahoo_player(player)

    assert result.player_id == "789"
    assert result.player_name == "Ja'Marr Chase"
    assert result.position == "WR"
    assert result.team_id == "CIN"
    assert result.league == "NFL"